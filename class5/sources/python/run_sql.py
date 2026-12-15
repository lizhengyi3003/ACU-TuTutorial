"""执行一个 .sql 文件里的语句，主要用于 SQLite 练习。

Windows 自带的 Python 里没有 sqlite3 命令行工具，用这个小脚本就能直接跑课堂上的 SQL 文件。

用法（在 class5 目录）：
    python sources/python/run_sql.py sources/sql/schema.sqlite.sql --db data/practice.db
    python sources/python/run_sql.py sources/sql/seed.sqlite.sql   --db data/practice.db
    python sources/python/run_sql.py sources/sql/query.sqlite.sql  --db data/practice.db

说明：
    SELECT / PRAGMA / WITH 开头的语句会把结果打印成表格，其余语句只报告影响行数。
    脚本按分号切分语句，所以不要写跨语句的复杂语法（触发器、存储过程）。
"""

import argparse
import sqlite3
from pathlib import Path


def split_statements(sql_text):
    """按分号切分语句，去掉整行注释和空行。"""
    statements = []
    buffer = []
    for raw_line in sql_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("--"):
            continue
        buffer.append(raw_line)
        if line.endswith(";"):
            statement = "\n".join(buffer).strip().rstrip(";").strip()
            if statement:
                statements.append(statement)
            buffer = []
    leftover = "\n".join(buffer).strip().rstrip(";").strip()
    if leftover:
        statements.append(leftover)
    return statements


def print_rows(cursor):
    rows = cursor.fetchall()
    headers = [item[0] for item in cursor.description] if cursor.description else []
    if not headers:
        print(f"（影响 {cursor.rowcount} 行）")
        return
    print(" | ".join(headers))
    print("-" * 40)
    for row in rows:
        print(" | ".join("" if value is None else str(value) for value in row))
    print(f"（{len(rows)} 行）\n")


def main():
    parser = argparse.ArgumentParser(description="执行 SQL 文件")
    parser.add_argument("sql_file")
    parser.add_argument("--db", default="data/practice.db", help="数据库文件路径")
    args = parser.parse_args()

    sql_path = Path(args.sql_file)
    db_path = Path(args.db)
    if not sql_path.exists():
        raise SystemExit(f"找不到 SQL 文件：{sql_path}")
    db_path.parent.mkdir(parents=True, exist_ok=True)

    statements = split_statements(sql_path.read_text(encoding="utf-8"))
    print(f"执行 {sql_path.name}，共 {len(statements)} 条语句，数据库 {db_path}\n")

    conn = sqlite3.connect(db_path)
    try:
        for index, statement in enumerate(statements, start=1):
            head = statement.split(maxsplit=1)[0].upper()
            first_line = statement.splitlines()[0][:60]
            print(f"-- [{index}] {first_line}")
            cursor = conn.execute(statement)
            if head in {"SELECT", "PRAGMA", "WITH", "EXPLAIN"}:
                print_rows(cursor)
            else:
                print(f"（影响 {cursor.rowcount} 行）\n")
        conn.commit()
    except sqlite3.Error as error:
        conn.rollback()
        raise SystemExit(f"SQL 出错：{error}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
