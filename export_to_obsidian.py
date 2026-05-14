#!/usr/bin/env python3
"""
將知識庫所有指引匯出為 Obsidian Markdown 檔案
"""
import os, re, psycopg2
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

VAULT = Path.home() / "Documents" / "Obsidian Vault" / "ED" / "急診知識庫"

FOLDER_MAP = {
    "Avoiding Common Errors in the Emergency Department, 3rd Edition": "Avoiding Common Errors",
    "Avoiding Common Errors in the ED (3rd Ed)": "Avoiding Common Errors",
    "Emergency Medicine Pearls Textbook": "EM Pearls",
    "Winters ME et al. (Wolters Kluwer, 2025)": "Avoiding Common Errors",
    "AHA / ILCOR": "指引",
    "AHA": "指引",
    "ESC": "指引",
    "ACEP": "指引",
    "SCCM / ESICM": "指引",
    "WHO": "指引",
}

TOPIC_TAGS = {
    "Resuscitation": ["復甦術", "ACLS"],
    "Cardiovascular": ["心臟血管"],
    "ACS": ["ACS", "急性冠心症"],
    "Arrhythmia": ["心律不整"],
    "Aortic Emergency": ["主動脈急症"],
    "Heart Failure": ["心臟衰竭"],
    "Pulmonary Embolism": ["肺栓塞"],
    "Stroke": ["腦中風"],
    "Sepsis": ["敗血症"],
    "Infectious Disease": ["感染症"],
    "Respiratory": ["呼吸"],
    "Neurology": ["神經"],
    "Trauma": ["外傷"],
    "Ultrasound": ["超音波", "POCUS"],
    "Procedural Skills": ["技術操作"],
    "Myocarditis": ["心肌炎"],
    "Hypertension": ["高血壓"],
}

def safe_filename(s):
    """清理非法檔名字元"""
    s = re.sub(r'[<>:"/\\|?*]', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s[:100]

def get_db():
    return psycopg2.connect(**{k: v for k, v in DB.items() if v})

def get_topic_tags(cur, gid):
    cur.execute("""
        SELECT t.name FROM em_topics t
        JOIN guideline_topics gt ON t.id = gt.topic_id
        WHERE gt.guideline_id = %s
    """, (gid,))
    tags = []
    for (name,) in cur.fetchall():
        tags.extend(TOPIC_TAGS.get(name, [name]))
    return tags

def build_md(row, topic_tags):
    gid, title, title_zh, org, year, url, content, summary = row

    display = title_zh or title
    folder_key = FOLDER_MAP.get(org, "其他")

    ch_match = re.search(r'Ch\.?(\d+)', title)
    ch_num = f"Ch{ch_match.group(1).zfill(3)}" if ch_match else ""

    # 決定 source 類型 tag
    if "Avoiding" in org or "Winters" in org:
        type_tag = "教科書章節"
    elif "Pearls" in org:
        type_tag = "教科書章節"
    else:
        type_tag = "臨床指引"

    # 組合 YAML tags（不含 #）
    yaml_tags = ["急診知識庫", type_tag] + topic_tags
    yaml_tag_lines = "\n".join(f"  - {t}" for t in yaml_tags)

    frontmatter_lines = [
        "---",
        f"tags:",
        yaml_tag_lines,
        f"type: {type_tag}",
        f"source: {org}",
    ]
    if year:
        frontmatter_lines.append(f"year: {year}")
    if url:
        frontmatter_lines.append(f"url: \"{url}\"")
    frontmatter_lines += [
        "updated: 2026-05-14",
        "---",
        "",
    ]

    lines = frontmatter_lines
    lines.append(f"# {display}")
    lines.append("")

    if summary:
        lines += ["## 臨床摘要", "", f"> {summary}", "", "---", ""]

    if content:
        lines += ["## 內容", "", content]

    lines += ["", "---", f"*急診醫學知識庫 | {org} | 更新：2026-05-14*"]

    return "\n".join(lines), folder_key, ch_num

def main():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, title, title_zh, organization, pub_year,
               source_url, content, clinical_summary
        FROM guidelines ORDER BY id
    """)
    rows = cur.fetchall()

    # 建立資料夾
    VAULT.mkdir(parents=True, exist_ok=True)
    for subfolder in set(FOLDER_MAP.values()) | {"其他", "指引"}:
        (VAULT / subfolder).mkdir(exist_ok=True)

    created = 0
    index_entries = {}

    for row in rows:
        gid = row[0]
        tags = get_topic_tags(cur, gid)
        md_content, folder_key, ch_num = build_md(row, tags)

        title_zh = row[2] or row[1]
        fname = safe_filename(title_zh)
        if ch_num:
            fname = f"{ch_num} {fname}"

        filepath = VAULT / folder_key / f"{fname}.md"
        filepath.write_text(md_content, encoding="utf-8")
        created += 1

        # 索引分類
        if folder_key not in index_entries:
            index_entries[folder_key] = []
        index_entries[folder_key].append((ch_num, title_zh, fname, folder_key))

        print(f"  ✅ {folder_key}/{fname}.md")

    # 建立索引檔
    idx_lines = [
        "---",
        "tags:",
        "  - 急診知識庫",
        "  - 知識庫索引",
        "type: 索引",
        "updated: 2026-05-14",
        "---",
        "",
        "# 急診醫學知識庫 索引",
        "",
        f"> 共 {created} 份指引／教科書章節",
        "",
        "---",
        "",
    ]

    for folder, entries in sorted(index_entries.items()):
        idx_lines.append(f"## {folder}")
        idx_lines.append("")
        for ch, title_zh, fname, fk in sorted(entries):
            idx_lines.append(f"- [[{fk}/{fname}|{title_zh}]]")
        idx_lines.append("")

    idx_lines += ["---",
                  "*急診醫學知識庫 | 更新日期：2026-05-14*"]

    (VAULT / "📋 索引.md").write_text("\n".join(idx_lines), encoding="utf-8")
    print(f"\n  📋 索引.md 已建立")

    cur.close()
    conn.close()
    print(f"\n✅ 完成！共匯出 {created} 份指引到：")
    print(f"   {VAULT}")

if __name__ == "__main__":
    main()
