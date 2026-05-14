#!/usr/bin/env python3
"""
針對 5 本核心急診期刊大量抓取（不限文章類型）
目標：每本期刊抓 1000 篇，共約 5000 篇
用法：python3 fetch_journals.py --days 1825
"""
import os, sys, json, time, requests
import psycopg2
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

DB = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME", "em_knowledge"),
    "user": os.getenv("DB_USER", os.environ.get("USER", "postgres")),
    "password": os.getenv("DB_PASSWORD", ""),
}
EMAIL = os.getenv("PUBMED_EMAIL", "glennxxx2002@gmail.com")
BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
BATCH_SIZE = 50

TARGET_JOURNALS = [
    ("Resuscitation",          "0300-9572"),
    ("American Journal of Emergency Medicine", "0735-6757"),
    ("Annals of Emergency Medicine",           "0196-0644"),
    ("Emergency Medicine Journal",             "1472-0205"),
    ("Academic Emergency Medicine",            "1069-6563"),
]

def get_db():
    return psycopg2.connect(**{k: v for k, v in DB.items() if v})

def pubmed_search(query, max_results=1000, days_back=1825):
    since = (datetime.now() - timedelta(days=days_back)).strftime("%Y/%m/%d")
    params = {
        "db": "pubmed", "term": query,
        "retmax": max_results, "retmode": "json",
        "sort": "pub_date", "datetype": "pdat",
        "mindate": since, "email": EMAIL,
    }
    try:
        r = requests.get(f"{BASE_URL}/esearch.fcgi", params=params, timeout=30)
        r.raise_for_status()
        return r.json().get("esearchresult", {}).get("idlist", [])
    except Exception as e:
        print(f"搜尋錯誤：{e}")
        return []

def fetch_details_xml(pmids):
    if not pmids: return []
    params = {
        "db": "pubmed", "id": ",".join(pmids),
        "retmode": "xml", "rettype": "abstract", "email": EMAIL,
    }
    try:
        r = requests.get(f"{BASE_URL}/efetch.fcgi", params=params, timeout=60)
        r.raise_for_status()
        return parse_xml(r.text)
    except Exception as e:
        print(f"  ⚠️  抓取錯誤：{e}")
        return []

def get_text(el, path, default=""):
    node = el.find(path)
    return (node.text or "").strip() if node is not None else default

def parse_xml(xml_text):
    articles = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return []
    for el in root.findall(".//PubmedArticle"):
        try:
            articles.append(parse_one(el))
        except:
            pass
    return articles

def parse_one(el):
    med = el.find("MedlineCitation")
    art = med.find("Article")
    pmid = get_text(med, "PMID")
    title = (get_text(art, "ArticleTitle") or "Untitled")[:500]
    authors = []
    for a in (art.find("AuthorList") or []):
        last = get_text(a, "LastName")
        ini  = get_text(a, "Initials")
        if last: authors.append(f"{last} {ini}".strip())
        if len(authors) >= 6: break
    journal_el = art.find("Journal")
    journal = get_text(journal_el, "Title") if journal_el else ""
    pub_date = None
    if journal_el:
        ji = journal_el.find("JournalIssue")
        pd = ji.find("PubDate") if ji else None
        if pd is not None:
            year = get_text(pd, "Year")
            month = get_text(pd, "Month") or "Jan"
            day   = get_text(pd, "Day") or "1"
            if year:
                for fmt in ["%Y %b %d", "%Y %B %d", "%Y %m %d"]:
                    try: pub_date = datetime.strptime(f"{year} {month} {day}", fmt).date(); break
                    except: pass
                if not pub_date:
                    try: pub_date = datetime.strptime(year, "%Y").date()
                    except: pass
    abstract_el = art.find("Abstract")
    abstract = ""
    if abstract_el:
        parts = []
        for txt in abstract_el.findall("AbstractText"):
            label = txt.get("Label", "")
            text  = (txt.text or "").strip()
            parts.append(f"{label}: {text}" if label and text else text)
        abstract = "\n".join(parts)[:5000]
    doi, is_free = "", False
    for aid in el.findall(".//ArticleId"):
        if aid.get("IdType") == "doi": doi = (aid.text or "").strip()[:200]
        if aid.get("IdType") == "pmc": is_free = True
    return {
        "pmid": pmid, "title": title, "abstract": abstract or None,
        "authors": authors, "journal": journal[:200],
        "pub_date": pub_date, "doi": doi or None,
        "is_free_full_text": is_free,
        "raw_json": json.dumps({"pmid": pmid, "parsed": True}),
    }

def upsert_article(cur, article):
    cur.execute("SELECT id FROM articles WHERE pmid = %s", (article["pmid"],))
    if cur.fetchone(): return None
    cur.execute("""
        INSERT INTO articles (pmid, title, abstract, authors, journal, pub_date,
                              doi, is_free_full_text, raw_json)
        VALUES (%(pmid)s, %(title)s, %(abstract)s, %(authors)s, %(journal)s,
                %(pub_date)s, %(doi)s, %(is_free_full_text)s, %(raw_json)s)
        RETURNING id
    """, article)
    return cur.fetchone()[0]

def run(days_back=1825, max_per_journal=1000):
    conn = get_db()
    cur = conn.cursor()
    grand_total = 0

    print(f"\n🎯 針對 5 本核心急診期刊抓取（近 {days_back} 天，每本最多 {max_per_journal} 篇）\n")

    for journal_name, issn in TARGET_JOURNALS:
        # 不限文章類型，抓所有有摘要的文章
        q = f'"{issn}"[ISSN] AND hasabstract'
        print(f"\n📰 {journal_name}", flush=True)

        pmids = pubmed_search(q, max_results=max_per_journal, days_back=days_back)
        if not pmids:
            print(f"   — 無結果")
            continue

        print(f"   找到 {len(pmids)} 篇 PMIDs，開始抓取...")
        new = 0
        for i in range(0, len(pmids), BATCH_SIZE):
            batch = pmids[i:i+BATCH_SIZE]
            arts = fetch_details_xml(batch)
            for a in arts:
                if upsert_article(cur, a):
                    new += 1
            conn.commit()
            print(f"   [{i+len(batch)}/{len(pmids)}] 新增 {new} 篇", end="\r", flush=True)
            time.sleep(0.35)

        print(f"   ✅ 搜尋 {len(pmids)} 筆，新增 {new} 篇          ")
        grand_total += new
        time.sleep(1)

    cur.close()
    conn.close()
    print(f"\n{'='*50}")
    print(f"✅ 完成！5 本期刊共新增 {grand_total} 篇文章")
    print(f"{'='*50}\n")

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--days", type=int, default=1825, help="回溯天數（預設 1825 = 5年）")
    p.add_argument("--max", type=int, default=1000, help="每本期刊最多篇數")
    args = p.parse_args()
    run(days_back=args.days, max_per_journal=args.max)
