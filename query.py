#!/usr/bin/env python3
"""
臨床查詢介面
用法：python3 query.py "sepsis"
      python3 query.py "PE treatment" --limit 10
"""
import os
import sys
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


def get_db():
    return psycopg2.connect(**{k: v for k, v in DB.items() if v})


def search(query: str, limit: int = 10):
    conn = get_db()
    cur = conn.cursor()

    # 英文 FTS（高精準）+ 所有關鍵字 AND ILIKE（支援縮寫、中文摘要）
    words = [w for w in query.split() if len(w) > 1]
    # 每個詞必須出現在 title OR abstract OR summary 的任一欄位
    and_clauses = " AND ".join(
        ["(a.title ILIKE %s OR a.clinical_summary ILIKE %s OR a.abstract ILIKE %s)"] * len(words)
    )
    ilike_params = []
    for w in words:
        p = f"%{w}%"
        ilike_params += [p, p, p]

    cur.execute(f"""
        SELECT
            a.pmid, a.title, a.journal, a.pub_date,
            a.study_design, a.evidence_level,
            a.clinical_summary, a.abstract, a.doi,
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
            OR ({and_clauses})
        ORDER BY rank DESC, a.pub_date DESC
        LIMIT %s
    """, [query, query, query] + ilike_params + [limit])

    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


def stats():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM articles")
    total = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM guidelines")
    guides = cur.fetchone()[0]
    cur.execute("""
        SELECT journal, COUNT(*) AS n
        FROM articles GROUP BY journal
        ORDER BY n DESC LIMIT 8
    """)
    journals = cur.fetchall()
    cur.close()
    conn.close()
    return total, guides, journals


def format_result(row):
    pmid, title, journal, pub_date, design, level, summary, abstract, doi, rank = row
    date_str = pub_date.strftime("%Y-%m") if pub_date else "N/A"
    level_str = f" [L{level}]" if level else ""
    design_str = f" ({design})" if design else ""

    lines = [
        f"{'─'*60}",
        f"📄 {title[:100]}",
        f"   {journal} · {date_str}{design_str}{level_str}",
        f"   PMID: {pmid}" + (f" | DOI: {doi}" if doi else ""),
    ]
    if summary:
        lines.append(f"\n   🔑 臨床重點：{summary[:300]}")
    elif abstract:
        lines.append(f"\n   摘要：{abstract[:200]}...")
    return "\n".join(lines)


def main():
    import argparse
    parser = argparse.ArgumentParser(description="EM Knowledge Base 查詢")
    parser.add_argument("query", nargs="?", help="搜尋關鍵字")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--stats", action="store_true", help="顯示資料庫統計")
    args = parser.parse_args()

    if args.stats or not args.query:
        total, guides, journals = stats()
        print(f"\n📊 資料庫統計")
        print(f"   文章：{total} 篇 | 指引：{guides} 份")
        print(f"\n   各期刊文章數：")
        for j, n in journals:
            print(f"   {n:4d}  {j}")
        if not args.query:
            print("\n用法：python3 query.py \"sepsis\"")
        return

    print(f"\n🔍 搜尋：{args.query}\n")
    rows = search(args.query, args.limit)
    if not rows:
        print("❌ 找不到相關文章，試試其他關鍵字")
        return
    for row in rows:
        print(format_result(row))
    print(f"\n共找到 {len(rows)} 篇")


if __name__ == "__main__":
    main()
