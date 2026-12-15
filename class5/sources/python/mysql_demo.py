r"""2-3 的示例：用 mysql-connector-python 连接 MySQL，做和 SQLite 一样的事。

准备工作：
    1. 已经安装并启动 MySQL Server（默认端口 3306）
    2. 已经创建练习库和账号，见 sources/sql/mysql_setup.sql
    3. 在虚拟环境里安装驱动：
           python -m venv .venv
           .\.venv\Scripts\python.exe -m pip install -r requirements-mysql.txt

配置连接信息（推荐用环境变量，不要把密码写进代码）：
    PowerShell：
        $env:MYSQL_HOST="127.0.0.1"
        $env:MYSQL_PORT="3306"
        $env:MYSQL_USER="class5"
        $env:MYSQL_PASSWORD="你自己设置的密码"
        $env:MYSQL_DATABASE="class5"

运行方式（在 class5 目录）：
    .\.venv\Scripts\python.exe sources/python/mysql_demo.py
"""

import os

try:
    import mysql.connector
    from mysql.connector import Error
except ImportError:
    raise SystemExit(
        "没有找到 mysql-connector-python。\n"
        "请先创建虚拟环境并安装依赖：\n"
        "    python -m venv .venv\n"
        "    .\\.venv\\Scripts\\python.exe -m pip install -r requirements-mysql.txt"
    )

CONFIG = {
    "host": os.environ.get("MYSQL_HOST", "127.0.0.1"),
    "port": int(os.environ.get("MYSQL_PORT", "3306")),
    "user": os.environ.get("MYSQL_USER", "class5"),
    "password": os.environ.get("MYSQL_PASSWORD", ""),
    "database": os.environ.get("MYSQL_DATABASE", "class5"),
    "charset": "utf8mb4",
}


def main():
    if not CONFIG["password"]:
        print("提示：还没有设置 MYSQL_PASSWORD，下面会尝试空密码连接。")

    conn = None
    try:
        conn = mysql.connector.connect(**CONFIG)
        print(f"已连接 {CONFIG['host']}:{CONFIG['port']}，库名 {CONFIG['database']}")
        print(f"MySQL 版本：{conn.get_server_info()}")

        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS demo_notes (
                id      INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
                author  VARCHAR(20)  NOT NULL,
                content VARCHAR(200) NOT NULL
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
            """
        )

        # MySQL 的占位符是 %s，不是 SQLite 的 ?
        cursor.execute("DELETE FROM demo_notes")
        cursor.execute(
            "INSERT INTO demo_notes (author, content) VALUES (%s, %s)",
            ("小明", "从 MySQL 写入"),
        )
        cursor.executemany(
            "INSERT INTO demo_notes (author, content) VALUES (%s, %s)",
            [("小红", "第二条"), ("小李", "第三条")],
        )
        # 连接默认不自动提交，和 sqlite3 一样需要 commit
        conn.commit()
        print(f"写入完成，新记录编号 {cursor.lastrowid}")

        cursor.execute("SELECT id, author, content FROM demo_notes ORDER BY id")
        print("\n== 全部记录 ==")
        for note_id, author, content in cursor.fetchall():
            print(f"#{note_id} {author}：{content}")

        cursor.execute("SELECT COUNT(*) FROM demo_notes")
        print(f"\n共 {cursor.fetchone()[0]} 条")
        cursor.close()

    except Error as error:
        # 2003 连不上服务，1045 账号或密码错误，1049 库不存在
        print(f"MySQL 报错：{error}")
        print("排查顺序：服务是否启动 -> 端口 -> 账号密码 -> 库是否已创建")
    finally:
        if conn is not None and conn.is_connected():
            conn.close()
            print("连接已关闭")


if __name__ == "__main__":
    main()
