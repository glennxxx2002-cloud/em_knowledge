#!/usr/bin/env python3
"""
翻譯 Obsidian 筆記中的英文內容為繁體中文
用法：
  python3 translate_obsidian.py topics      # 只翻主題摘要
  python3 translate_obsidian.py guidelines  # 只翻指引章節
  python3 translate_obsidian.py all         # 全部（預設）
"""
import re, time, sys
from pathlib import Path
from deep_translator import GoogleTranslator

VAULT      = Path.home() / "Documents" / "Obsidian Vault" / "ED"
TOPIC_DIR  = VAULT / "急診主題摘要"
GUIDE_DIRS = [
    VAULT / "急診知識庫" / "Avoiding Common Errors",
    VAULT / "急診知識庫" / "EM Pearls",
]
DELAY = 0.4  # 每次 API 呼叫間隔（秒）


# ─── 翻譯工具 ──────────────────────────────────────────────────────────────────

def clean_for_translate(text: str) -> str:
    """清理文字，移除可能導致翻譯失敗的特殊格式"""
    # 移除 structured abstract 標籤前綴（OBJECTIVE:, BACKGROUND: 等）
    text = re.sub(r'^(OBJECTIVE|BACKGROUND|METHODS|RESULTS|CONCLUSIONS?|IMPORTANCE|'
                  r'PURPOSE|AIM|INTRODUCTION|CONCLUSION|DESIGN|SETTING|PARTICIPANTS?|'
                  r'MEASURES?|FINDINGS?|INTERVENTIONS?|MAIN OUTCOME MEASURES?):\s*',
                  r'\1：', text, flags=re.MULTILINE | re.IGNORECASE)
    return text.strip()


def tr(text: str, max_chunk: int = 3500) -> str:
    """翻譯英文為繁體中文，自動分段 + 重試"""
    text = text.strip()
    if not text:
        return text

    clean = clean_for_translate(text)
    api = GoogleTranslator(source="en", target="zh-TW")

    def _translate_once(t):
        for attempt in range(3):
            try:
                result = api.translate(t)
                time.sleep(DELAY)
                if result:
                    return result
            except Exception:
                time.sleep(DELAY * (attempt + 2))
        return None

    if len(clean) <= max_chunk:
        result = _translate_once(clean)
        return result if result else text

    # 長文字：按段落切分
    paragraphs = clean.split("\n\n")
    chunks, cur = [], ""
    for p in paragraphs:
        if len(cur) + len(p) + 2 <= max_chunk:
            cur += p + "\n\n"
        else:
            if cur: chunks.append(cur.strip())
            cur = p + "\n\n"
    if cur: chunks.append(cur.strip())

    results = []
    for chunk in chunks:
        result = _translate_once(chunk)
        results.append(result if result else chunk)
    return "\n\n".join(results)


def is_english(text: str) -> bool:
    """判斷是否主要為英文（ASCII 比例 > 55%）"""
    if not text or len(text) < 15:
        return False
    return sum(1 for c in text if ord(c) < 128) / len(text) > 0.55


# ─── 主題摘要翻譯 ─────────────────────────────────────────────────────────────
# 格式：
#   ### N. English Title
#   > **Journal** · date · PMID: xxx
#   > DOI: xxx
#   (blank)
#   Abstract snippet...
#   (blank)
#   ### N+1. ...

def process_topic_file(path: Path) -> bool:
    content = path.read_text(encoding="utf-8")
    # 已翻譯過：含 "> *English Title*" italic 行（不是 > **bold**）
    if re.search(r'^> \*[^*]', content, re.MULTILINE):
        return False

    lines  = content.split("\n")
    output = []
    i      = 0
    changed = False

    while i < len(lines):
        line = lines[i]

        # ── 文章標題行 ──────────────────────────────
        m = re.match(r'^(### \d+\. )(.+)$', line)
        if m and is_english(m.group(2)):
            eng = m.group(2)
            zh  = tr(eng)
            if zh and zh != eng:
                output.append(f"{m.group(1)}{zh}")
                output.append(f"> *{eng}*")
                changed = True
            else:
                output.append(line)
            i += 1
            continue

        # ── 期刊 metadata 行（blockquote > **Journal**）──
        if re.match(r'^> \*\*', line):
            output.append(line)
            i += 1
            # DOI 行
            while i < len(lines) and lines[i].startswith("> DOI:"):
                output.append(lines[i]); i += 1
            # 空行
            while i < len(lines) and lines[i] == "":
                output.append(lines[i]); i += 1
            # 收集摘要段落（到下一個空行或標題為止）
            abstract_parts = []
            while i < len(lines) and lines[i] != "" and not lines[i].startswith("#"):
                abstract_parts.append(lines[i]); i += 1
            abstract = " ".join(abstract_parts).strip()

            if abstract and is_english(abstract):
                zh_abs = tr(abstract)
                if zh_abs and zh_abs != abstract:
                    output.append(zh_abs)
                    output.append("")
                    output.append(f"<details><summary>原文</summary>{abstract}</details>")
                    changed = True
                    continue
            # 未翻譯：原樣輸出
            output.extend(abstract_parts)
            continue

        output.append(line)
        i += 1

    if changed:
        path.write_text("\n".join(output), encoding="utf-8")
    return changed


# ─── 指引章節翻譯 ─────────────────────────────────────────────────────────────
# 把 ## 內容（英文）替換成 ## 內容（中文翻譯）+ 原文折疊區塊

def process_guideline_file(path: Path) -> bool:
    content = path.read_text(encoding="utf-8")
    if "## 內容（中文翻譯）" in content:
        return False

    m = re.search(r'^## 內容\n\n(.*?)(\n\n---|\Z)', content, re.DOTALL | re.MULTILINE)
    if not m:
        return False

    eng = m.group(1).strip()
    if not eng or not is_english(eng):
        return False

    print(f"（{len(eng)} 字）", end=" ", flush=True)
    zh = tr(eng)
    if not zh or zh == eng:
        print("跳過")
        return False

    new_block = (
        "## 內容（中文翻譯）\n\n"
        + zh
        + "\n\n<details><summary>原文 (English)</summary>\n\n"
        + eng
        + "\n\n</details>"
        + m.group(2)
    )
    new_content = content[: m.start()] + new_block + content[m.end() :]
    path.write_text(new_content, encoding="utf-8")
    print("✅")
    return True


# ─── 主程式 ───────────────────────────────────────────────────────────────────

def run_topics():
    files = sorted(f for f in TOPIC_DIR.glob("*.md") if not f.name.startswith("📋"))
    print(f"\n📚 主題摘要（{len(files)} 個檔案）：翻譯文章標題＋摘要")
    for idx, path in enumerate(files, 1):
        print(f"  [{idx:2}/{len(files)}] {path.stem}", end=" ", flush=True)
        changed = process_topic_file(path)
        print("✅" if changed else "（跳過）")


def run_guidelines():
    print("\n📖 指引章節：翻譯英文 ## 內容")
    for gdir in GUIDE_DIRS:
        files = sorted(gdir.glob("*.md"))
        print(f"\n  📁 {gdir.name}（{len(files)} 個）")
        for idx, path in enumerate(files, 1):
            print(f"  [{idx:2}/{len(files)}] {path.stem[:55]}", end=" ", flush=True)
            changed = process_guideline_file(path)
            if not changed:
                print("（跳過）")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("all", "topics"):
        run_topics()
    if mode in ("all", "guidelines"):
        run_guidelines()
    print("\n✅ 完成！")


if __name__ == "__main__":
    main()
