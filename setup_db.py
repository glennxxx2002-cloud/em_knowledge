#!/usr/bin/env python3
"""
一鍵建立 Emergency Medicine 知識資料庫
執行方式：python3 setup_db.py
"""
import subprocess
import sys
import os

DB_NAME = "em_knowledge"
DB_USER = os.environ.get("USER", "postgres")
SCHEMA_FILE = os.path.join(os.path.dirname(__file__), "schema.sql")

def run(cmd, capture=True):
    result = subprocess.run(cmd, shell=True, capture_output=capture, text=True)
    return result

def check_postgres():
    paths = [
        "/Applications/Postgres.app/Contents/Versions/latest/bin/psql",
        "/opt/homebrew/bin/psql",
        "/usr/local/bin/psql",
    ]
    for p in paths:
        if os.path.exists(p):
            return p
    r = run("which psql")
    if r.returncode == 0:
        return r.stdout.strip()
    return None

def install_python_deps():
    print("📦 安裝 Python 套件...")
    req = os.path.join(os.path.dirname(__file__), "requirements.txt")
    r = run(f"{sys.executable} -m pip install -r {req} -q", capture=False)
    if r.returncode != 0:
        print("⚠️  套件安裝有警告，但可能不影響使用")

def setup_database(psql):
    print(f"\n🗄️  建立資料庫 [{DB_NAME}]...")
    run(f'{psql} -U {DB_USER} -c "CREATE DATABASE {DB_NAME};" 2>/dev/null')
    r = run(f'{psql} -U {DB_USER} -d {DB_NAME} -f {SCHEMA_FILE}')
    if r.returncode != 0:
        print(f"❌ 建立 Schema 失敗：\n{r.stderr}")
        return False
    print("✅ 資料庫與 Schema 建立完成")
    return True

def write_env(psql_dir):
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    content = f"""# Emergency Medicine Knowledge Base
DB_HOST=localhost
DB_PORT=5432
DB_NAME={DB_NAME}
DB_USER={DB_USER}
DB_PASSWORD=
PSQL_BIN={psql_dir}
PUBMED_EMAIL=your_email@example.com
"""
    with open(env_path, "w") as f:
        f.write(content)
    print(f"✅ 設定檔寫入：{env_path}")
    print("   ⚠️  請編輯 .env，把 PUBMED_EMAIL 改成您的 email")

def main():
    print("=" * 50)
    print("  EM Knowledge Base — 初始化設定")
    print("=" * 50)

    psql = check_postgres()
    if not psql:
        print("""
❌ 找不到 PostgreSQL！

請先安裝 Postgres.app：
1. 前往 https://postgresapp.com
2. 下載並拖曳到 Applications
3. 打開 Postgres.app，按下「Initialize」
4. 重新執行此腳本
""")
        sys.exit(1)

    print(f"✅ 找到 PostgreSQL：{psql}")
    psql_dir = os.path.dirname(psql)

    install_python_deps()
    if not setup_database(psql):
        sys.exit(1)
    write_env(psql_dir)

    print("""
╔══════════════════════════════════════╗
║  ✅ 設定完成！                        ║
║                                      ║
║  下一步：                             ║
║  python3 fetch_articles.py           ║
║  （開始下載急診文獻）                  ║
╚══════════════════════════════════════╝
""")

if __name__ == "__main__":
    main()
