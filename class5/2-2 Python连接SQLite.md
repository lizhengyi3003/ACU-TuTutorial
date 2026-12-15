# 2-2 Python连接SQLite

上一节在数据库文件里建好了表。这一节让 Python 直接操作它：程序启动时连上数据库，收到留言就插入，页面需要就查询。SQLite 是 Python 标准库自带的，不需要 `pip install`。

## 1. 连接数据库

```python
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DB_PATH = BASE_DIR / "data" / "comments.db"

DB_PATH.parent.mkdir(parents=True, exist_ok=True)
conn = sqlite3.connect(DB_PATH)
```

`sqlite3.connect()` 的规则很省心：文件存在就打开，不存在就创建一个空库。所以第一次运行不需要手工建文件。路径沿用 1-3 的写法，以脚本位置为基准，避免“在别的目录运行就找不到库”。

`connect()` 之后不要忘记最后 `conn.close()`，否则文件可能被一直占用。

## 2. 游标与按列名取值

```python
conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
cursor = conn.execute("SELECT id, author FROM comments")
row = cursor.fetchone()
print(row["author"])   # 有 row_factory 时可以按列名取值
```

默认查询返回的是元组，`row[1]` 这种下标写法过两天就看不懂了。设置 `row_factory = sqlite3.Row` 之后既能按列名访问，也能 `dict(row)` 转成字典，后面做前端接口时正好用得上。

## 3. 建表

```python
conn.executescript("""
CREATE TABLE IF NOT EXISTS comments (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    author     TEXT    NOT NULL,
    content    TEXT    NOT NULL,
    created_at TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
);
""")
conn.commit()
```

`execute()` 执行一条语句，`executescript()` 可以执行用分号隔开的多条。加上 `IF NOT EXISTS` 以后，每次启动都执行一次也不会报错，这叫**幂等**。

## 4. 插入：一定要用参数

```python
cursor = conn.execute(
    "INSERT INTO comments (author, content) VALUES (?, ?)",
    ("小明", "第一次写数据库"),
)
print(cursor.lastrowid)   # 新记录的编号
conn.commit()
```

`?` 是占位符，真实的值通过第二个参数的元组传进去。这样做有两个原因：

1. **安全。** 如果有人把正文写成 `'); DROP TABLE comments; --`，字符串拼接会让这条命令真的执行，这叫 SQL 注入。参数化之后，它只会被当成一段普通文本存起来。
2. **省事。** 引号、换行、单引号都不用自己转义，中文也不会出问题。

```python
# 错误写法，绝对不要这样
conn.execute(f"INSERT INTO comments (author, content) VALUES ('{author}', '{content}')")
```

一次插入多条用 `executemany()`，参数是“列表里放元组”：

```python
rows = [("小红", "第二条"), ("小李", "第三条")]
conn.executemany("INSERT INTO comments (author, content) VALUES (?, ?)", rows)
```

## 5. 提交与事务

sqlite3 默认开启事务：`INSERT`、`UPDATE`、`DELETE` 执行完只是“待提交”，必须 `conn.commit()` 才真正写进文件。不提交就关程序，改动会丢。

```python
try:
    conn.execute("UPDATE comments SET content = ? WHERE id = ?", ("新正文", 1))
    conn.commit()
except sqlite3.Error:
    conn.rollback()   # 出错就撤销这一批改动
    raise
```

`with sqlite3.connect(...) as conn:` 这种写法会在退出时自动提交，但它**不会关闭连接**，所以常见做法是 `try / finally` 里显式 `close()`，或者用 `contextlib.closing`。

## 6. 查询

```python
# 取一条
one = conn.execute(
    "SELECT id, author, content FROM comments WHERE id = ?", (1,)
).fetchone()

# 取全部
rows = conn.execute(
    "SELECT id, author, content FROM comments ORDER BY id DESC LIMIT ?", (20,)
).fetchall()

# 边查边处理，数据多时更省内存
for row in conn.execute("SELECT author, content FROM comments"):
    print(f"{row['author']}：{row['content']}")
```

单元素元组要写 `(1,)`，少了逗号就只是一个整数，`execute` 会报参数数量不对。**注意 `LIMIT ?` 后面也要用参数传数字**，不能直接拼字符串。

把整套流程跑一遍：

```powershell
python sources/python/sqlite_demo.py
```

[示例代码](sources/python/sqlite_demo.py)会依次演示建表、插入、批量插入、条件查询、修改删除，最后故意制造一次错误再 `rollback()`，输出里能看到“回滚前 2 条，回滚后 2 条”。

## 7. 常见报错

| 报错 | 原因 | 处理 |
| --- | --- | --- |
| `no such table: comments` | 表没建，或连到了另一个库文件 | 确认先执行建表，打印 `DB_PATH` 看路径 |
| `sqlite3.IntegrityError: NOT NULL constraint failed` | 必填字段传了 `None` | 入库前先 `strip()` 并校验 |
| `CHECK constraint failed` | 超过表上定义的长度 | 提示用户改短，而不是偷偷截断 |
| `ProgrammingError: ... 1 was supplied` | 占位符和参数个数不一致 | 数一数 `?` 的个数，单元素加逗号 |
| `OperationalError: database is locked` | 另一个程序正在写，且没提交 | 尽快 `commit()`，检查是否有未关闭的连接 |
| `OperationalError: unable to open database file` | 目录不存在 | 先 `mkdir(parents=True, exist_ok=True)` |

## 8. 动手练习

写一个 `count_by_author(conn, author)`，用 SQL 的 `COUNT(*)` 直接数出某人的留言条数，不要把所有行取回 Python 再数。再写 `latest(conn, n)`，返回最新的 n 条，要求 `n` 通过参数传入。

下一节：[MySQL入门](2-3%20MySQL入门.md)。扩展阅读：[Python 官方 sqlite3 文档](https://docs.python.org/zh-cn/3/library/sqlite3.html)。
