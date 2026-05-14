#!/usr/bin/env python3
"""
依主題建立 Obsidian 筆記：每個主題含前 30 篇文獻摘要 + 對應指引章節連結
"""
import os, psycopg2
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

DB = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME", "em_knowledge"),
    "user": os.getenv("DB_USER", os.environ.get("USER", "postgres")),
    "password": os.getenv("DB_PASSWORD", ""),
}

VAULT = Path.home() / "Documents" / "Obsidian Vault" / "ED" / "急診主題摘要"
GUIDE_VAULT = "ED/急診知識庫"  # 相對於 vault root，用於 Obsidian 連結

TOPICS = [
    {
        "name": "OHCA 心跳停止與復甦術",
        "tags": "#OHCA #CPR #ACLS #復甦術",
        "keywords": ["cardiac arrest", "CPR", "resuscitation", "ROSC", "defibrillation", "epinephrine", "ECMO"],
        "guide_keywords": ["CPR", "ACLS", "cardiac arrest", "心跳停止", "復甦", "ECMO"],
    },
    {
        "name": "敗血症 Sepsis",
        "tags": "#敗血症 #Sepsis #感染症",
        "keywords": ["sepsis", "septic shock", "bacteremia", "organ dysfunction", "lactate", "antibiotics"],
        "guide_keywords": ["Sepsis", "sepsis", "敗血症"],
    },
    {
        "name": "急性冠心症 ACS",
        "tags": "#ACS #STEMI #NSTEMI #心肌梗塞",
        "keywords": ["acute coronary syndrome", "STEMI", "NSTEMI", "troponin", "myocardial infarction", "ACS"],
        "guide_keywords": ["ACS", "STEMI", "冠心症", "troponin", "胸痛"],
    },
    {
        "name": "主動脈急症",
        "tags": "#主動脈 #主動脈剝離 #AorticDissection",
        "keywords": ["aortic dissection", "aortic aneurysm", "aortic syndrome", "Stanford"],
        "guide_keywords": ["aortic dissection", "主動脈剝離", "主動脈"],
    },
    {
        "name": "肺栓塞 Pulmonary Embolism",
        "tags": "#肺栓塞 #PE #DVT",
        "keywords": ["pulmonary embolism", "PE", "DVT", "anticoagulation", "thrombolysis", "PERC", "Wells"],
        "guide_keywords": ["Pulmonary Embolism", "肺栓塞", "thrombolytic"],
    },
    {
        "name": "腦中風 Stroke",
        "tags": "#腦中風 #Stroke #TIA #溶栓",
        "keywords": ["stroke", "ischemic stroke", "hemorrhagic stroke", "thrombolysis", "tPA", "TIA", "penumbra"],
        "guide_keywords": ["Stroke", "中風", "thrombolysis", "tPA"],
    },
    {
        "name": "急性心臟衰竭 Heart Failure",
        "tags": "#心臟衰竭 #HeartFailure #SCAPE #肺水腫",
        "keywords": ["acute heart failure", "cardiogenic pulmonary edema", "SCAPE", "BNP", "nitroglycerin", "diuretic"],
        "guide_keywords": ["heart failure", "心臟衰竭", "SCAPE", "硝酸甘油", "cardiogenic shock"],
    },
    {
        "name": "心律不整 Arrhythmia",
        "tags": "#心律不整 #Arrhythmia #VT #VF #AF #SVT",
        "keywords": ["arrhythmia", "ventricular tachycardia", "ventricular fibrillation", "atrial fibrillation", "SVT", "WPW", "pacing"],
        "guide_keywords": ["Arrhythmia", "VT", "VF", "AF", "WPW", "心律不整", "SVT", "pacing"],
    },
    {
        "name": "呼吸道處置與插管",
        "tags": "#插管 #RSI #呼吸道 #Airway #機械通氣",
        "keywords": ["intubation", "RSI", "rapid sequence", "airway management", "mechanical ventilation", "HFNC", "BiPAP"],
        "guide_keywords": ["插管", "RSI", "airway", "intubat", "ventilat", "呼吸道"],
    },
    {
        "name": "外傷 Trauma",
        "tags": "#外傷 #Trauma #出血 #大量輸血",
        "keywords": ["trauma", "hemorrhagic shock", "massive transfusion", "FAST", "damage control", "TXA"],
        "guide_keywords": ["trauma", "外傷", "transfusion", "輸血", "REBOA"],
    },
    {
        "name": "急性腹痛",
        "tags": "#急腹症 #腹痛 #闌尾炎 #腸繫膜缺血",
        "keywords": ["acute abdomen", "appendicitis", "bowel obstruction", "mesenteric ischemia", "peritonitis", "cholecystitis"],
        "guide_keywords": ["腹痛", "闌尾炎", "腸繫膜", "appendic", "mesenteric", "膽囊"],
    },
    {
        "name": "頭暈與暈厥",
        "tags": "#頭暈 #暈厥 #Vertigo #Syncope #BPPV",
        "keywords": ["vertigo", "dizziness", "syncope", "BPPV", "HINTS", "vestibular", "orthostatic"],
        "guide_keywords": ["syncope", "暈厥", "vertigo", "dizziness", "BPPV"],
    },
    {
        "name": "急性頭痛與蜘蛛網膜下腔出血",
        "tags": "#頭痛 #SAH #蜘蛛網膜下腔出血 #腦膜炎",
        "keywords": ["subarachnoid hemorrhage", "SAH", "thunderclap headache", "meningitis", "intracranial", "lumbar puncture"],
        "guide_keywords": ["SAH", "subarachnoid", "頭痛", "腦膜炎", "meningitis"],
    },
    {
        "name": "急診發燒與感染",
        "tags": "#發燒 #感染 #肺炎 #UTI #敗血症",
        "keywords": ["fever", "pneumonia", "urinary tract infection", "cellulitis", "neutropenic", "procalcitonin"],
        "guide_keywords": ["fever", "發燒", "pneumonia", "肺炎", "infection", "感染"],
    },
    {
        "name": "毒物急診 Toxicology",
        "tags": "#毒物 #Toxicology #藥物過量",
        "keywords": ["toxicology", "overdose", "poisoning", "antidote", "naloxone", "activated charcoal"],
        "guide_keywords": ["toxicology", "毒物", "overdose", "中毒"],
    },
    {
        "name": "急診超音波 POCUS",
        "tags": "#超音波 #POCUS #床邊超音波",
        "keywords": ["point-of-care ultrasound", "POCUS", "bedside ultrasound", "FAST", "echocardiography", "lung ultrasound"],
        "guide_keywords": ["超音波", "POCUS", "ultrasound", "膽道"],
    },
    {
        "name": "高血壓急症",
        "tags": "#高血壓 #高血壓急症 #HypertensiveEmergency",
        "keywords": ["hypertensive emergency", "hypertensive crisis", "nicardipine", "labetalol", "MAP reduction"],
        "guide_keywords": ["高血壓急症", "hypertensive", "血壓"],
    },
    {
        "name": "急診心電圖 ECG",
        "tags": "#ECG #心電圖 #STEMI #LBBB #Sgarbossa",
        "keywords": ["ECG", "electrocardiogram", "ST elevation", "LBBB", "Sgarbossa", "Brugada", "QT prolongation"],
        "guide_keywords": ["ECG", "心電圖", "ST segment", "LBBB", "RBBB", "lead"],
    },
    {
        "name": "休克 Shock",
        "tags": "#休克 #Shock #升壓藥 #血流動力學",
        "keywords": ["shock", "vasopressors", "norepinephrine", "dopamine", "hemodynamic", "fluid resuscitation"],
        "guide_keywords": ["shock", "休克", "vasopressor", "升壓", "hemodynamic"],
    },
    {
        "name": "急診程序技術",
        "tags": "#操作技術 #程序 #Procedure #插管 #胸腔穿刺",
        "keywords": ["procedure", "thoracentesis", "pericardiocentesis", "cricothyrotomy", "chest tube", "central line"],
        "guide_keywords": ["procedure", "技術", "PEG", "thoracotomy", "pacing", "Bougie"],
    },
]


def get_db():
    return psycopg2.connect(**{k: v for k, v in DB.items() if v})


def search_articles(cur, keywords, limit=30):
    """全文搜尋 + ILIKE 搜尋文章"""
    query_str = " ".join(keywords[:4])
    words = keywords[:6]
    ilike_parts = " OR ".join(
        ["(a.title ILIKE %s OR a.abstract ILIKE %s)"] * len(words)
    )
    ilike_params = []
    for w in words:
        p = f"%{w}%"
        ilike_params += [p, p]

    cur.execute(f"""
        SELECT DISTINCT a.pmid, a.title, a.journal, a.pub_date,
               a.abstract, a.doi,
               CASE
                 WHEN to_tsvector('english', coalesce(a.title,'') || ' ' || coalesce(a.abstract,''))
                      @@ plainto_tsquery('english', %s)
                 THEN ts_rank(
                   to_tsvector('english', coalesce(a.title,'') || ' ' || coalesce(a.abstract,'')),
                   plainto_tsquery('english', %s)) + 1.0
                 ELSE 0.1
               END AS rank
        FROM articles a
        WHERE
          to_tsvector('english', coalesce(a.title,'') || ' ' || coalesce(a.abstract,''))
              @@ plainto_tsquery('english', %s)
          OR ({ilike_parts})
        ORDER BY rank DESC, a.pub_date DESC NULLS LAST
        LIMIT %s
    """, [query_str, query_str, query_str] + ilike_params + [limit])
    return cur.fetchall()


def search_guidelines(cur, keywords):
    """搜尋相關指引章節"""
    results = []
    for kw in keywords:
        cur.execute("""
            SELECT title, title_zh, organization
            FROM guidelines
            WHERE title ILIKE %s OR title_zh ILIKE %s OR content ILIKE %s
            LIMIT 5
        """, [f"%{kw}%", f"%{kw}%", f"%{kw}%"])
        results.extend(cur.fetchall())
    # 去重
    seen = set()
    unique = []
    for r in results:
        if r[0] not in seen:
            seen.add(r[0])
            unique.append(r)
    return unique[:8]


def format_obsidian(topic, articles, guidelines):
    import re
    name = topic["name"]
    # 將 "#tag1 #tag2" 轉成 YAML list（去掉 #）
    raw_tags = topic["tags"].split()
    yaml_tags = ["急診知識庫", "主題摘要", "PubMed文獻"] + [t.lstrip("#") for t in raw_tags]
    yaml_tag_lines = "\n".join(f"  - {t}" for t in yaml_tags)

    lines = [
        "---",
        "tags:",
        yaml_tag_lines,
        "type: 主題摘要",
        f"articles: {len(articles)}",
        "updated: 2026-05-14",
        "---",
        "",
        f"# {name}",
        "",
    ]

    # 相關指引章節
    if guidelines:
        lines += ["## 相關指引章節", ""]
        for title, title_zh, org in guidelines:
            display = title_zh or title
            ch_match = re.search(r'Ch\.?(\d+)', title)
            ch_num = f"Ch{ch_match.group(1).zfill(3)} " if ch_match else ""
            safe = re.sub(r'[<>:"/\\|?*]', '', display)[:80]
            fname = f"{ch_num}{safe}"
            subfolder = "Avoiding Common Errors" if "Avoiding" in org or "Winters" in org else ("EM Pearls" if "Pearls" in org else "指引")
            lines.append(f"- [[{GUIDE_VAULT}/{subfolder}/{fname}|{display}]]")
        lines += ["", "---", ""]

    # 文獻摘要
    lines += ["## 文獻摘要（依相關度排序）", ""]

    for i, row in enumerate(articles, 1):
        pmid, title, journal, pub_date, abstract, doi = row[:6]
        date_str = pub_date.strftime("%Y-%m") if pub_date else "N/A"
        journal_short = (journal or "")[:60]

        lines += [f"### {i}. {title[:100]}"]
        lines += [f"> **{journal_short}** · {date_str} · PMID: {pmid}"]
        if doi:
            lines += [f"> DOI: {doi}"]
        if abstract:
            snippet = abstract.replace("\n", " ")[:250].strip()
            if len(abstract) > 250:
                snippet += "..."
            lines += ["", snippet]
        lines += [""]

    lines += [
        "---",
        f"*急診醫學知識庫 | 主題：{name} | 共 {len(articles)} 篇文獻*",
    ]

    return "\n".join(lines)


def main():
    conn = get_db()
    cur = conn.cursor()

    VAULT.mkdir(parents=True, exist_ok=True)

    index_lines = [
        "---",
        "tags:",
        "  - 急診知識庫",
        "  - 主題索引",
        "type: 索引",
        "updated: 2026-05-14",
        "---",
        "",
        "# 急診主題文獻摘要 索引",
        "",
        f"> 共 {len(TOPICS)} 個主題  |  資料來源：PubMed + 93 份指引",
        "> 更新日期：2026-05-14",
        "",
        "---",
        "",
    ]

    for topic in TOPICS:
        name = topic["name"]
        print(f"🔍 處理：{name}", end=" ", flush=True)

        articles = search_articles(cur, topic["keywords"], limit=30)
        guidelines = search_guidelines(cur, topic["guide_keywords"])

        md = format_obsidian(topic, articles, guidelines)

        safe_name = name.replace("/", "、").replace(":", "").strip()
        filepath = VAULT / f"{safe_name}.md"
        filepath.write_text(md, encoding="utf-8")

        print(f"→ {len(articles)} 篇文章，{len(guidelines)} 份指引")
        index_lines.append(f"- [[ED/急診主題摘要/{safe_name}|{name}]] — {len(articles)} 篇文獻")

    # 索引
    index_lines += ["", "---", "*急診醫學知識庫 | 2026-05-14*"]
    (VAULT / "📋 主題索引.md").write_text("\n".join(index_lines), encoding="utf-8")

    cur.close()
    conn.close()
    print(f"\n✅ 完成！已建立 {len(TOPICS)} 個主題筆記 + 索引")
    print(f"   位置：{VAULT}")


if __name__ == "__main__":
    main()
