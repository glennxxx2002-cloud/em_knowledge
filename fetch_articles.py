#!/usr/bin/env python3
"""
從 PubMed 自動抓取急診醫學文獻，存入資料庫
執行方式：python3 fetch_articles.py
"""
import os
import sys
import json
import time
import requests
import psycopg2
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

# ── 設定 ──────────────────────────────────────────────
DB = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME", "em_knowledge"),
    "user": os.getenv("DB_USER", os.environ.get("USER", "postgres")),
    "password": os.getenv("DB_PASSWORD", ""),
}
EMAIL = os.getenv("PUBMED_EMAIL", "user@example.com")

# 監控的急診期刊
EM_JOURNALS = {
    "Annals of Emergency Medicine": "0196-0644",
    "Academic Emergency Medicine": "1069-6563",
    "Emergency Medicine Journal": "1472-0205",
    "American Journal of Emergency Medicine": "0735-6757",
    "Resuscitation": "0300-9572",
    "Prehospital Emergency Care": "1090-3127",
}

# 補充主題搜尋
EM_QUERIES = [
    'sepsis[MeSH] AND emergency[tiab] AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '("cardiac arrest" OR ACLS OR CPR) AND ("systematic review"[pt] OR "review"[pt])',
    'stroke[MeSH] AND emergency AND thrombolysis',
    '"pulmonary embolism" AND emergency AND management AND ("review"[pt])',
    'trauma AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    # 急性腹痛
    '"acute abdominal pain" AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "review"[pt])',
    '"acute appendicitis" AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"acute cholecystitis" AND emergency AND management AND ("review"[pt] OR "systematic review"[pt])',
    '"acute pancreatitis" AND emergency AND management AND ("review"[pt] OR "guideline"[pt])',
    '"bowel obstruction" AND emergency AND management AND ("review"[pt] OR "systematic review"[pt])',
    '"peptic ulcer" AND perforation AND emergency AND ("review"[pt] OR "systematic review"[pt])',
    '"mesenteric ischemia" AND emergency AND diagnosis AND ("review"[pt])',
    '"diverticulitis" AND emergency AND management AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"ectopic pregnancy" AND emergency AND diagnosis AND management',
    '"renal colic" OR "ureteral stone" AND emergency AND ("review"[pt] OR "systematic review"[pt])',
    '"abdominal aortic aneurysm" AND emergency AND rupture AND ("review"[pt])',
    'cholangitis AND emergency AND ("review"[pt] OR "systematic review"[pt])',
    '"appendicitis" AND nonoperative AND antibiotics AND ("randomized"[pt] OR "systematic review"[pt])',
    '"acute abdomen" AND emergency AND management AND ("review"[pt] OR "guideline"[pt])',
    # 急性胸痛
    '"acute chest pain" AND emergency AND diagnosis AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "review"[pt])',
    '"acute coronary syndrome" AND emergency AND diagnosis AND management AND ("review"[pt] OR "guideline"[pt])',
    '"NSTEMI" AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "guideline"[pt])',
    '"high-sensitivity troponin" AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"HEART score" OR "TIMI score" OR "GRACE score" AND chest pain AND emergency AND ("review"[pt] OR "meta-analysis"[pt])',
    '"aortic dissection" AND emergency AND diagnosis AND management AND ("review"[pt] OR "systematic review"[pt])',
    '"spontaneous pneumothorax" AND emergency AND management AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"pericarditis" AND emergency AND management AND ("review"[pt] OR "guideline"[pt])',
    '"myocarditis" AND emergency AND diagnosis AND management AND ("review"[pt])',
    '"pulmonary embolism" AND emergency AND diagnosis AND ("PERC" OR "Wells" OR "Geneva") AND ("review"[pt] OR "meta-analysis"[pt])',
    '"chest pain" AND emergency AND "low risk" AND rapid AND evaluation AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"takotsubo" AND emergency AND ("review"[pt] OR "systematic review"[pt])',
    '"esophageal rupture" OR "Boerhaave" AND emergency AND ("review"[pt])',
    '"cardiac tamponade" AND emergency AND diagnosis AND management AND ("review"[pt])',
    '"STEMI" AND emergency AND "door-to-balloon" AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "guideline"[pt])',
    # 急性頭痛
    '"acute headache" AND emergency AND diagnosis AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "review"[pt])',
    '"subarachnoid hemorrhage" AND emergency AND diagnosis AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"thunderclap headache" AND emergency AND evaluation AND ("review"[pt] OR "systematic review"[pt])',
    '"lumbar puncture" AND "subarachnoid hemorrhage" AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"CT angiography" AND "subarachnoid hemorrhage" AND emergency AND ("review"[pt] OR "meta-analysis"[pt])',
    '"meningitis" AND emergency AND diagnosis AND management AND ("systematic review"[pt] OR "review"[pt] OR "guideline"[pt])',
    '"bacterial meningitis" AND emergency AND antibiotics AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"intracranial hypertension" AND emergency AND management AND ("review"[pt] OR "systematic review"[pt])',
    '"migraine" AND emergency AND treatment AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"cerebral venous thrombosis" AND emergency AND diagnosis AND management AND ("review"[pt])',
    '"idiopathic intracranial hypertension" AND emergency AND ("review"[pt] OR "systematic review"[pt])',
    '"Ottawa subarachnoid" OR "Ottawa SAH" AND headache AND emergency AND ("review"[pt] OR "meta-analysis"[pt])',
    '"carotid dissection" OR "vertebral dissection" AND emergency AND headache AND ("review"[pt])',
    '"hypertensive emergency" AND headache AND management AND ("review"[pt] OR "systematic review"[pt])',
    '"reversible cerebral vasoconstriction" AND emergency AND ("review"[pt])',
    # 急性頭暈
    '"acute dizziness" AND emergency AND diagnosis AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "review"[pt])',
    '"vertigo" AND emergency AND diagnosis AND management AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"BPPV" OR "benign paroxysmal positional vertigo" AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"Epley maneuver" AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"central vertigo" AND emergency AND diagnosis AND ("review"[pt] OR "systematic review"[pt])',
    '"posterior stroke" AND dizziness AND emergency AND diagnosis AND ("review"[pt] OR "meta-analysis"[pt])',
    '"HINTS exam" OR "HINTS plus" AND emergency AND dizziness AND ("review"[pt] OR "meta-analysis"[pt])',
    '"vestibular neuritis" AND emergency AND treatment AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"Meniere disease" AND emergency AND management AND ("review"[pt] OR "systematic review"[pt])',
    '"orthostatic hypotension" AND emergency AND dizziness AND ("review"[pt] OR "systematic review"[pt])',
    '"cerebellar stroke" AND emergency AND diagnosis AND ("review"[pt] OR "systematic review"[pt])',
    '"labyrinthitis" AND emergency AND treatment AND ("review"[pt])',
    '"syncope" AND dizziness AND emergency AND evaluation AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"TIA" AND dizziness AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"posterior circulation" AND stroke AND emergency AND diagnosis AND ("review"[pt] OR "systematic review"[pt])',
    # 急診發燒
    '"fever" AND emergency AND diagnosis AND management AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "review"[pt])',
    'sepsis AND emergency AND "early goal" AND management AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"neutropenic fever" AND emergency AND management AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "guideline"[pt])',
    '"febrile neutropenia" AND emergency AND antibiotics AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"fever without source" AND emergency AND ("infant" OR "pediatric") AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"urinary tract infection" AND emergency AND diagnosis AND management AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"pyelonephritis" AND emergency AND treatment AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "review"[pt])',
    '"skin soft tissue infection" AND emergency AND management AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"cellulitis" AND emergency AND diagnosis AND treatment AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"pneumonia" AND emergency AND diagnosis AND management AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "guideline"[pt])',
    '"community-acquired pneumonia" AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"endocarditis" AND emergency AND diagnosis AND ("systematic review"[pt] OR "review"[pt])',
    '"septic arthritis" AND emergency AND diagnosis AND management AND ("review"[pt] OR "systematic review"[pt])',
    '"heat stroke" AND emergency AND management AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "review"[pt])',
    '"malaria" AND emergency AND diagnosis AND treatment AND ("systematic review"[pt] OR "review"[pt])',
    '"dengue" AND emergency AND management AND ("systematic review"[pt] OR "review"[pt])',
    '"fever returning traveler" AND emergency AND ("review"[pt] OR "systematic review"[pt])',
    '"drug fever" AND emergency AND diagnosis AND ("review"[pt])',
    '"procalcitonin" AND emergency AND fever AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"blood culture" AND emergency AND fever AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    # OHCA / 心律不整急救
    '"out-of-hospital cardiac arrest" AND management AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "guideline"[pt])',
    '"cardiac arrest" AND resuscitation AND outcomes AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"ventricular fibrillation" AND emergency AND treatment AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "review"[pt])',
    '"ventricular tachycardia" AND emergency AND management AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "guideline"[pt])',
    '"pulseless electrical activity" AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "review"[pt])',
    'asystole AND cardiac arrest AND emergency AND resuscitation AND ("review"[pt] OR "systematic review"[pt])',
    '"defibrillation" AND "ventricular fibrillation" AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"targeted temperature management" OR "therapeutic hypothermia" AND cardiac arrest AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"ROSC" AND "post-cardiac arrest" AND care AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "review"[pt])',
    '"CPR quality" AND cardiac arrest AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"ECMO" AND "cardiac arrest" AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"epinephrine" AND "cardiac arrest" AND outcomes AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"amiodarone" OR "lidocaine" AND "ventricular fibrillation" AND cardiac arrest AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"reversible causes" AND cardiac arrest AND "4H4T" AND emergency AND ("review"[pt])',
    '"dispatcher-assisted CPR" AND "out-of-hospital cardiac arrest" AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"return of spontaneous circulation" AND predictors AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"double sequential defibrillation" AND refractory AND "ventricular fibrillation" AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"point-of-care ultrasound" AND cardiac arrest AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"bystander CPR" AND "out-of-hospital cardiac arrest" AND outcomes AND ("systematic review"[pt] OR "meta-analysis"[pt])',
    '"post-resuscitation" AND care AND emergency AND ("systematic review"[pt] OR "meta-analysis"[pt] OR "guideline"[pt])',
]

BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
BATCH_SIZE = 20


def get_db():
    params = {k: v for k, v in DB.items() if v}
    return psycopg2.connect(**params)


def pubmed_search(query: str, max_results: int = 50, days_back: int = 90):
    since = (datetime.now() - timedelta(days=days_back)).strftime("%Y/%m/%d")
    params = {
        "db": "pubmed",
        "term": query,
        "retmax": max_results,
        "retmode": "json",
        "sort": "pub_date",
        "datetype": "pdat",
        "mindate": since,
        "email": EMAIL,
    }
    try:
        r = requests.get(f"{BASE_URL}/esearch.fcgi", params=params, timeout=30)
        r.raise_for_status()
        return r.json().get("esearchresult", {}).get("idlist", [])
    except Exception as e:
        print(f"搜尋錯誤：{e}")
        return []


def fetch_details_xml(pmids: list) -> list:
    """用 XML 格式抓取文章詳細資料（官方推薦格式）"""
    if not pmids:
        return []
    params = {
        "db": "pubmed",
        "id": ",".join(pmids),
        "retmode": "xml",
        "rettype": "abstract",
        "email": EMAIL,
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
    if node is None:
        return default
    return (node.text or "").strip()


def parse_xml(xml_text: str) -> list:
    articles = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as e:
        print(f"  ⚠️  XML 解析錯誤：{e}")
        return []

    for article_el in root.findall(".//PubmedArticle"):
        try:
            articles.append(parse_one(article_el))
        except Exception as e:
            print(f"  ⚠️  解析文章錯誤：{e}")
    return articles


def parse_one(el) -> dict:
    med = el.find("MedlineCitation")
    art = med.find("Article")

    pmid = get_text(med, "PMID")

    # Title
    title = get_text(art, "ArticleTitle")
    if not title:
        title = "Untitled"
    title = title[:500]

    # Authors
    authors = []
    for a in (art.find("AuthorList") or []):
        last = get_text(a, "LastName")
        initials = get_text(a, "Initials")
        if last:
            authors.append(f"{last} {initials}".strip())
        if len(authors) >= 6:
            break

    # Journal
    journal_el = art.find("Journal")
    journal = get_text(journal_el, "Title") if journal_el else ""

    # Publication date
    pub_date = None
    pd = None
    if journal_el:
        ji = journal_el.find("JournalIssue")
        if ji:
            pd = ji.find("PubDate")
    if pd is not None:
        year = get_text(pd, "Year")
        month = get_text(pd, "Month") or "Jan"
        day = get_text(pd, "Day") or "1"
        if year:
            for fmt in ["%Y %b %d", "%Y %B %d", "%Y %m %d"]:
                try:
                    pub_date = datetime.strptime(f"{year} {month} {day}", fmt).date()
                    break
                except ValueError:
                    continue
            if not pub_date:
                try:
                    pub_date = datetime.strptime(year, "%Y").date()
                except ValueError:
                    pass

    # Abstract
    abstract_el = art.find("Abstract")
    abstract = ""
    if abstract_el:
        parts = []
        for txt in abstract_el.findall("AbstractText"):
            label = txt.get("Label", "")
            text = (txt.text or "").strip()
            if label and text:
                parts.append(f"{label}: {text}")
            elif text:
                parts.append(text)
        abstract = "\n".join(parts)[:5000]

    # DOI & PMC
    doi = ""
    is_free = False
    for aid in el.findall(".//ArticleId"):
        if aid.get("IdType") == "doi":
            doi = (aid.text or "").strip()[:200]
        if aid.get("IdType") == "pmc":
            is_free = True

    return {
        "pmid": pmid,
        "title": title,
        "abstract": abstract or None,
        "authors": authors,
        "journal": journal[:200],
        "pub_date": pub_date,
        "doi": doi or None,
        "is_free_full_text": is_free,
        "raw_json": json.dumps({"pmid": pmid, "parsed": True}),
    }


def upsert_article(cur, article: dict):
    cur.execute("SELECT id FROM articles WHERE pmid = %s", (article["pmid"],))
    if cur.fetchone():
        return None

    cur.execute("""
        INSERT INTO articles (pmid, title, abstract, authors, journal, pub_date,
                              doi, is_free_full_text, raw_json)
        VALUES (%(pmid)s, %(title)s, %(abstract)s, %(authors)s, %(journal)s,
                %(pub_date)s, %(doi)s, %(is_free_full_text)s, %(raw_json)s)
        RETURNING id
    """, article)
    return cur.fetchone()[0]


def run_fetch(days_back: int = 90):
    conn = get_db()
    cur = conn.cursor()
    total_new = 0

    print(f"\n📡 搜尋近 {days_back} 天的急診文獻...\n")

    # 1. 急診期刊
    for journal, issn in EM_JOURNALS.items():
        q = (f'"{issn}"[ISSN] AND '
             f'(review[pt] OR "systematic review"[pt] OR "randomized controlled trial"[pt])')
        print(f"  [{journal}]", end=" ", flush=True)
        pmids = pubmed_search(q, max_results=30, days_back=days_back)
        if not pmids:
            print("— 無新文章")
            continue

        new = 0
        for i in range(0, len(pmids), BATCH_SIZE):
            batch = pmids[i:i + BATCH_SIZE]
            arts = fetch_details_xml(batch)
            for a in arts:
                if upsert_article(cur, a):
                    new += 1
            time.sleep(0.4)

        conn.commit()
        print(f"搜尋 {len(pmids)} 筆，新增 {new} 篇")
        total_new += new
        time.sleep(0.5)

    # 2. 特定主題
    print("\n📡 搜尋特定臨床主題...\n")
    for q in EM_QUERIES:
        print(f"  [{q[:55]}...]", end=" ", flush=True)
        pmids = pubmed_search(q, max_results=20, days_back=days_back)
        if not pmids:
            print("— 無新文章")
            continue

        new = 0
        for i in range(0, len(pmids), BATCH_SIZE):
            batch = pmids[i:i + BATCH_SIZE]
            arts = fetch_details_xml(batch)
            for a in arts:
                if upsert_article(cur, a):
                    new += 1
            time.sleep(0.4)

        conn.commit()
        print(f"搜尋 {len(pmids)} 筆，新增 {new} 篇")
        total_new += new
        time.sleep(0.5)

    cur.close()
    conn.close()
    print(f"\n✅ 完成！共新增 {total_new} 篇文章")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", type=int, default=90)
    args = parser.parse_args()
    run_fetch(args.days)
