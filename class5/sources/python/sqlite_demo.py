"""2-2 的示例：用 Python 标准库 sqlite3 完成建表、增删改查。

运行方式（在 class5 目录）：
    python sources/python/sqlite_demo.py

每次运行会重建 data/demo.db 中的 demo_notes 表，方便反复练习。
"""

import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "demo.db"


def connect(db_path=DB_PATH):
    db_path.parent.mkdir(parents=True, exist_ok=True)
    # row_factory 让查询结果可以用 row["author"] 按列名取值
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def main():
    conn = connect()
    try:
        print(f"数据库文件：{DB_PATH}")

        # 1. 建表。先删掉旧表，保证每次运行结果一致
        conn.execute("DROP TABLE IF EXISTS demo_notes")
        conn.execute(
            """
            CREATE TABLE demo_notes (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                author  TEXT NOT NULL,
                content TEXT NOT NULL
            )
            """
        )

        # 2. 插入一条，占位符用 ?，参数放在元组里
        cursor = conn.execute(
            "INSERT INTO demo_notes (author, content) VALUES (?, ?)",
            ("小明", "第一次写数据库"),
        )
        print(f"插入 1 条，编号 {cursor.lastrowid}")

        # 3. 一次插入多条，注意是“列表里放元组”
        rows = [("小红", "第二条"), ("小李", "第三条")]
        conn.executemany(
            "INSERT INTO demo_notes (author, content) VALUES (?, ?)", rows
        )
        print(f"批量插入 {len(rows)} 条，累计受影响 {conn.total_changes} 行")

        # 提交之后，其他程序才能看到这些数据
        conn.commit()

        # 4. 查询
        print("\n== 全部记录 ==")
        for row in conn.execute("SELECT id, author, content FROM demo_notes ORDER BY id"):
            print(f"#{row['id']} {row['author']}：{row['content']}")

        print("\n== 条件查询 ==")
        one = conn.execute(
            "SELECT id, author, content FROM demo_notes WHERE author = ?", ("小红",)
        ).fetchone()
        print(f"作者为小红的记录：{dict(one)}" if one else "没有找到")

        # 5. 修改与删除
        conn.execute("UPDATE demo_notes SET content = ? WHERE id = ?", ("改过的正文", 1))
        conn.execute("DELETE FROM demo_notes WHERE id = ?", (3,))
        conn.commit()
        print(f"\n修改 1 条、删除 1 条后剩余：{conn.execute('SELECT COUNT(*) FROM demo_notes').fetchone()[0]} 条")

        # 6. 事务：故意出错，看看 rollback 的效果
        before = conn.execute("SELECT COUNT(*) FROM demo_notes").fetchone()[0]
        try:
            conn.execute(
                "INSERT INTO demo_notes (author, content) VALUES (?, ?)", ("小刚", "这条要撤回")
            )
            raise RuntimeError("假装中途出错")
        except RuntimeError as error:
            conn.rollback()
            print(f"触发回滚：{error}")
        after = conn.execute("SELECT COUNT(*) FROM demo_notes").fetchone()[0]
        print(f"回滚前 {before} 条，回滚后 {after} 条")
    finally:
        # 无论成功失败都关闭连接，释放文件句柄
        conn.close()
        print("连接已关闭")


if __name__ == "__main__":
    main()
