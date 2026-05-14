#!/bin/bash
# 在其他電腦上執行此腳本，即可連接至主機的急診知識庫
# 使用方式：bash setup_remote.sh

set -e

HOST_IP="192.168.50.138"   # 主機 IP（若主機 IP 變動請更新此處）
DB_PORT="5432"
DB_NAME="em_knowledge"
DB_USER="huangjialun"

echo "=============================="
echo " 急診醫學知識庫 — 遠端設定"
echo "=============================="

# 1. 確認 Python3
if ! command -v python3 &>/dev/null; then
    echo "❌ 找不到 python3，請先安裝 Python 3.9+"
    exit 1
fi

# 2. 複製 em_knowledge 資料夾（若尚未存在）
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="$HOME/em_knowledge"

if [ "$SCRIPT_DIR" != "$TARGET_DIR" ]; then
    echo "📁 複製 em_knowledge 到 $TARGET_DIR ..."
    cp -r "$SCRIPT_DIR" "$TARGET_DIR"
fi

cd "$TARGET_DIR"

# 3. 安裝 Python 套件
echo "📦 安裝 Python 依賴套件..."
pip3 install psycopg2-binary python-dotenv requests --quiet

# 4. 寫入 .env（指向主機）
cat > .env <<EOF
DB_HOST=$HOST_IP
DB_PORT=$DB_PORT
DB_NAME=$DB_NAME
DB_USER=$DB_USER
DB_PASSWORD=
PUBMED_EMAIL=glennxxx2002@gmail.com
EOF

echo "⚙️  已設定 .env（DB_HOST=$HOST_IP）"

# 5. 測試連線
echo "🔌 測試資料庫連線..."
python3 - <<'PYEOF'
import os
from dotenv import load_dotenv
load_dotenv()
import psycopg2
try:
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
    )
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM articles")
    n = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM guidelines")
    g = cur.fetchone()[0]
    print(f"✅ 連線成功！資料庫：{n} 篇文章 | {g} 份指引")
    conn.close()
except Exception as e:
    print(f"❌ 連線失敗：{e}")
    print(f"   請確認主機（{os.getenv('DB_HOST')}）已開機且在同一網路")
PYEOF

echo ""
echo "=============================="
echo "✅ 設定完成！"
echo ""
echo "使用方式："
echo "  cd ~/em_knowledge"
echo "  python3 query.py \"sepsis\""
echo "  python3 query.py \"STEMI\" --limit 15"
echo "=============================="
