"""留言板命令行程序：把 class4 的数组版留言板改成 SQLite 版本。

在 class5 目录下运行：
    python sources/python/board.py add "小明" "第五课报到"
    python sources/python/board.py list
    python sources/python/board.py search 数据库
    python sources/python/board.py delete 1
    python sources/python/board.py export
    python sources/python/board.py stats

数据库文件默认放在 class5/data/comments.db，运行后自动创建。
"""

import argparse
import csv
import sqlite3
import sys
from pathlib import Path

# __file__ 是当前脚本的路径，parents[2] 正好是 class5 目录。
# 这样无论终端当前在哪个目录，数据都写到同一个位置。
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "comments.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS comments (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    author     TEXT    NOT NULL,
    content    TEXT    NOT NULL,
    created_at TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
);
"""


def connect(db_path=DB_PATH):
    """建立连接，并让查询结果支持按列名访问。"""
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    init_db(conn)
    return conn


def init_db(conn):
    conn.executescript(SCHEMA)
    conn.commit()


def clean(value, field, limit):
    """去掉两端空白并校验长度，返回干净的字符串。"""
    text = (value or "").strip()
    if not text:
        raise ValueError(f"{field}不能为空")
    if len(text) > limit:
        raise ValueError(f"{field}最多{limit}个字符，当前{len(text)}个")
    return text


def add_comment(conn, author, content):
    author = clean(author, "作者", 20)
    content = clean(content, "正文", 200)
    cursor = conn.execute(
        "INSERT INTO comments (author, content) VALUES (?, ?)",
        (author, content),
    )
    conn.commit()
    return cursor.lastrowid


def list_comments(conn, limit=20):
    cursor = conn.execute(
        "SELECT id, author, content, created_at FROM comments "
        "ORDER BY id DESC LIMIT ?",
        (limit,),
    )
    return cursor.fetchall()


def search_comments(conn, keyword):
    pattern = f"%{keyword.strip()}%"
    cursor = conn.execute(
        "SELECT id, author, content, created_at FROM comments "
        "WHERE content LIKE ? OR author LIKE ? "
        "ORDER BY id DESC",
        (pattern, pattern),
    )
    return cursor.fetchall()


def delete_comment(conn, comment_id):
    cursor = conn.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
    conn.commit()
    return cursor.rowcount > 0


def count_by_author(conn):
    cursor = conn.execute(
        "SELECT author, COUNT(*) AS total FROM comments "
        "GROUP BY author ORDER BY total DESC, author"
    )
    return cursor.fetchall()


def export_csv(conn, path):
    rows = conn.execute(
        "SELECT id, author, content, created_at FROM comments ORDER BY id"
    ).fetchall()
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    # newline="" 和 utf-8-sig 是为了让 Excel 打开中文不乱码
    with open(path, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "author", "content", "created_at"])
        for row in rows:
            writer.writerow([row["id"], row["author"], row["content"], row["created_at"]])
    return path, len(rows)


def show(rows):
    if not rows:
        print("（没有符合条件的留言）")
        return
    for row in rows:
        print(f"#{row['id']:<3} {row['author']}：{row['content']}  [{row['created_at']}]")
    print(f"共 {len(rows)} 条")


def build_parser():
    parser = argparse.ArgumentParser(description="SQLite 版留言板")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="添加一条留言")
    add.add_argument("author")
    add.add_argument("content")

    show_cmd = sub.add_parser("list", help="按编号倒序列出留言")
    show_cmd.add_argument("--limit", type=int, default=20)

    search = sub.add_parser("search", help="按关键词搜索")
    search.add_argument("keyword")

    delete = sub.add_parser("delete", help="按编号删除")
    delete.add_argument("id", type=int)

    sub.add_parser("stats", help="统计每位作者的留言数")
    sub.add_parser("export", help="导出为 data/comments.csv")

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    conn = connect()
    try:
        print(f"数据库文件：{DB_PATH}")
        if args.command == "add":
            new_id = add_comment(conn, args.author, args.content)
            print(f"已添加，编号{new_id}")
        elif args.command == "list":
            show(list_comments(conn, args.limit))
        elif args.command == "search":
            show(search_comments(conn, args.keyword))
        elif args.command == "delete":
            print("已删除" if delete_comment(conn, args.id) else f"没有编号{args.id}的留言")
        elif args.command == "stats":
            rows = count_by_author(conn)
            if not rows:
                print("（还没有留言）")
            for row in rows:
                print(f"{row['author']}：{row['total']}条")
        elif args.command == "export":
            path, total = export_csv(conn, DATA_DIR / "comments.csv")
            print(f"已导出{total}条到 {path}")
    except ValueError as error:
        print(f"输入有误：{error}")
        return 1
    except sqlite3.Error as error:
        print(f"数据库出错：{error}")
        return 1
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
