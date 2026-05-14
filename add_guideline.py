#!/usr/bin/env python3
"""
手動新增臨床指引到資料庫
用法：python3 add_guideline.py
"""
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME", "em_knowledge"),
    "user": os.getenv("DB_USER", os.environ.get("USER", "postgres")),
    "password": os.getenv("DB_PASSWORD", ""),
}

# 預設常用急診指引清單（可手動補充內容）
DEFAULT_GUIDELINES = [
    {
        "title": "2020 AHA Guidelines for CPR and ECC",
        "title_zh": "2020 AHA 心肺復甦及緊急心血管照護指引",
        "organization": "AHA / ILCOR",
        "pub_year": 2020,
        "source_url": "https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines",
        "topic": "ACLS",
    },
    {
        "title": "Surviving Sepsis Campaign: International Guidelines 2021",
        "title_zh": "2021 拯救敗血症運動：國際指引",
        "organization": "SCCM / ESICM",
        "pub_year": 2021,
        "source_url": "https://www.survivingsepsis.org/guidelines",
        "topic": "Sepsis",
    },
    {
        "title": "ACEP Clinical Policy: Thrombolytics for Acute Ischemic Stroke",
        "title_zh": "ACEP 急性缺血性腦中風血栓溶解療法臨床政策",
        "organization": "ACEP",
        "pub_year": 2015,
        "source_url": "https://www.acep.org",
        "topic": "Stroke",
    },
    {
        "title": "2019 ESC Guidelines on Pulmonary Embolism",
        "title_zh": "2019 ESC 肺栓塞指引",
        "organization": "ESC",
        "pub_year": 2019,
        "source_url": "https://www.escardio.org/guidelines",
        "topic": "Pulmonary Embolism",
    },
    {
        "title": "WHO ETAT+ Emergency Triage Assessment and Treatment",
        "title_zh": "WHO 急診分診評估與治療",
        "organization": "WHO",
        "pub_year": 2016,
        "source_url": "https://www.who.int",
        "topic": "Resuscitation",
    },
]


def get_db():
    return psycopg2.connect(**{k: v for k, v in DB.items() if v})


def add_defaults():
    conn = get_db()
    cur = conn.cursor()
    added = 0
    for g in DEFAULT_GUIDELINES:
        topic = g.pop("topic", None)
        cur.execute("""
            INSERT INTO guidelines (title, title_zh, organization, pub_year, source_url)
            VALUES (%(title)s, %(title_zh)s, %(organization)s, %(pub_year)s, %(source_url)s)
            ON CONFLICT DO NOTHING
            RETURNING id
        """, g)
        row = cur.fetchone()
        if row and topic:
            gid = row[0]
            cur.execute("SELECT id FROM em_topics WHERE name = %s", (topic,))
            tid = cur.fetchone()
            if tid:
                cur.execute("""
                    INSERT INTO guideline_topics (guideline_id, topic_id)
                    VALUES (%s, %s) ON CONFLICT DO NOTHING
                """, (gid, tid[0]))
            added += 1
    conn.commit()
    cur.close()
    conn.close()
    print(f"✅ 新增 {added} 份預設指引")


def add_custom():
    print("\n新增自訂指引（按 Enter 跳過可選欄位）")
    title = input("標題（必填）：").strip()
    if not title:
        return
    title_zh = input("中文標題：").strip() or None
    org = input("發布機構（如 ACEP / AHA）：").strip() or None
    year = input("年份：").strip()
    year = int(year) if year.isdigit() else None
    url = input("來源 URL：").strip() or None
    content = input("內容摘要（可貼入重點，或留空）：").strip() or None

    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO guidelines (title, title_zh, organization, pub_year, source_url, content)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT DO NOTHING RETURNING id
    """, (title, title_zh, org, year, url, content))
    row = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    if row:
        print(f"✅ 指引已新增（id={row[0]}）")
    else:
        print("⚠️  指引已存在（標題重複）")


if __name__ == "__main__":
    import sys
    if "--defaults" in sys.argv:
        add_defaults()
    else:
        print("1. 新增預設指引清單")
        print("2. 手動輸入新指引")
        choice = input("選擇 (1/2)：").strip()
        if choice == "1":
            add_defaults()
        else:
            add_custom()
