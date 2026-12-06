import os
import re
import getpass
import pyodbc
from pathlib import Path


# SQL ディレクトリ
#SQL_DIR = (
#    Path(os.environ["LOCALAPPDATA"])
#    / "setupSQLView"
#    / "sql"
#)
SQL_DIR = ( Path.cwd() / "sql")

# Server 名を入力
server = input("SQL Server [localhost\\SQLEXPRESS]: ").strip()

if not server:
    server = r"localhost\SQLEXPRESS"


# 接続文字列を作成
if server.lower() in (
    "localhost",
    ".",
    r"localhost\sqlexpress"
):
    # Windows 認証
    connection_str = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={server};"
        "DATABASE=Sw;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

else:
    # SQL Server 認証
    user = input("User ID: ")
    password = getpass.getpass("Password: ")

    connection_str = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={server};"
        "DATABASE=Sw;"
        f"UID={user};"
        f"PWD={password};"
        "TrustServerCertificate=yes;"
    )


# 接続確認
try:
    with pyodbc.connect(connection_str) as conn:
        print("Connected successfully.\n")

except pyodbc.Error as ex:
    print(f"Connection failed: {ex}")
    raise SystemExit(1)


# SQL ファイル実行
list_file = SQL_DIR / "sqls.list"

if not list_file.exists():
    print(f"File not found: {list_file}")
    raise SystemExit(1)


def exe_sql(sqlfile):

    print(f"Executing: {sqlfile}")

    sql = sqlfile.read_text(encoding="utf-8-sig")

    # GO でバッチを分割
    batches = re.split(
        r"^\s*GO\s*(?:--.*)?$",
        sql,
        flags=re.MULTILINE | re.IGNORECASE
    )

    with pyodbc.connect(connection_str) as conn:

        cursor = conn.cursor()

        for batch in batches:

            if not batch.strip():
                continue

            cursor.execute(batch)

        conn.commit()


for line in list_file.read_text(encoding="utf-8-sig").splitlines():

    filename = line.strip()

    if not filename or filename.startswith("#"):
        continue

    sqlfile = SQL_DIR  / filename

    if not sqlfile.exists():
        print(f"File not found: {sqlfile}")
        continue

    try:
        exe_sql(sqlfile)

    except Exception as ex:
        print(f"ERROR: {ex}")
        raise SystemExit(1)


print("\nAll SQL files executed.")
