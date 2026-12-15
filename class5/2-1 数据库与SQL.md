# 2-1 数据库与SQL

class4 的留言板把评论放在一个数组里，浏览器一刷新，新留言就没了。1-3 用 JSON 文件留住了数据，但要实现“查小明的留言”“按时间倒序”“删掉第 3 条”，就得自己写一堆循环。数据库把这些操作变成了几条固定的句子。

## 1. 表、行、列

关系型数据库用“表”存数据。一张表很像 Excel 的一张工作表：列有名字和类型，每一行是一条完整记录。留言板只需要一张表：

| 列名 | 类型 | 含义 | 约束 |
| --- | --- | --- | --- |
| `id` | 整数 | 编号，自动增长 | 主键，唯一 |
| `author` | 文本 | 作者 | 不能为空，1~20 字符 |
| `content` | 文本 | 正文 | 不能为空，1~200 字符 |
| `created_at` | 文本 | 创建时间 | 默认取当前时间 |

**主键（PRIMARY KEY）** 是这一行的身份证。有了它，删除、修改时才能准确指向某一条，而不是“删第一条含‘你好’的”。

## 2. 建表

Windows 的 Python 一般不带 `sqlite3` 命令行工具，所以课程准备了一个小脚本 `run_sql.py`，直接执行 `.sql` 文件。在 `class5` 目录运行：

```powershell
python sources/python/run_sql.py sources/sql/schema.sqlite.sql --db data/practice.db
```

`--db` 指定数据库文件，不存在会自动创建。脚本执行的核心内容就是 [schema.sqlite.sql](sources/sql/schema.sqlite.sql)：

```sql
DROP TABLE IF EXISTS comments;

CREATE TABLE comments (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    author     TEXT    NOT NULL,
    content    TEXT    NOT NULL,
    created_at TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
    CHECK (length(trim(author)) BETWEEN 1 AND 20),
    CHECK (length(trim(content)) BETWEEN 1 AND 200)
);
```

SQL 不区分大小写，关键字习惯写大写，表名列名写小写。语句末尾的分号表示一条语句结束。`DROP TABLE IF EXISTS` 表示“如果表已存在就先删掉”，方便反复练习，**真实项目里不要随便执行它**。

和 JavaScript 的差别值得留意：SQL 的字符串用单引号，双引号留给表名和列名；注释用 `--`。

## 3. 插入数据

```powershell
python sources/python/run_sql.py sources/sql/seed.sqlite.sql --db data/practice.db
```

```sql
INSERT INTO comments (author, content) VALUES
    ('小明', '第五课报到'),
    ('小红', '我想学习数据库'),
    ('小明', 'SQL 比想象中简单'),
    ('小李', '外键是什么意思'),
    ('小红', '我把留言存进 SQLite 了');
```

`INSERT INTO 表名 (列名...) VALUES (值...)`。列的个数和顺序必须和值的个数、顺序对得上。`id` 和 `created_at` 没有写，因为一个会自动增长，一个有默认值。

## 4. 查询：SQL 的核心

```powershell
python sources/python/run_sql.py sources/sql/query.sqlite.sql --db data/practice.db
```

这个文件包含九条语句，一条一条看：

```sql
-- 全部，按编号升序
SELECT id, author, content, created_at FROM comments ORDER BY id;

-- 只要部分列，并起别名
SELECT author AS 作者, content AS 正文 FROM comments;

-- 条件筛选
SELECT id, author, content FROM comments WHERE author = '小明';

-- 模糊匹配：正文里含“SQL”
SELECT id, author, content FROM comments WHERE content LIKE '%SQL%';

-- 最新的三条
SELECT id, author, content, created_at FROM comments
ORDER BY id DESC LIMIT 3;

-- 每位作者发了几条
SELECT author, COUNT(*) AS total FROM comments
GROUP BY author ORDER BY total DESC, author;
```

几条规则：

- `SELECT *` 表示所有列，调试时方便，写程序时最好只取需要的列。
- `WHERE` 后面是条件，`AND`、`OR` 可以组合，字符串要加单引号。
- `LIKE '%SQL%'` 中 `%` 代表任意多个字符，`_` 代表一个字符。
- `ORDER BY` 默认升序（`ASC`），`DESC` 是降序。多条留言时间相同时，加上 `, id` 让顺序稳定。
- `LIMIT` 限制返回行数，留言板列表接口一般都会带上它。

`COUNT(*)` 这类“把多行合成一行”的函数叫聚合函数，常见的有 `COUNT`、`SUM`、`AVG`、`MAX`、`MIN`。配合 `GROUP BY` 就是按某个字段分组统计。

## 5. 修改与删除

```sql
UPDATE comments SET content = '第五课报到（已修改）' WHERE id = 1;
DELETE FROM comments WHERE id = 5;
```

`UPDATE` 少了 `WHERE` 会改掉整张表，`DELETE` 少了 `WHERE` 会清空整张表，而且没有“撤销”。**动手改一处。** 养成这样的习惯：先把 `WHERE` 那部分写成 `SELECT` 跑一遍，确认命中的正是想改的行，再换成 `UPDATE` 或 `DELETE`。

## 6. 约束：让数据库帮你把关

1-2 的 `make_comment()` 用 Python 校验长度。问题在于，别人写另一个程序直接连库的时候，可以绕过你的函数。约束写在表上，谁都绕不过去：

| 约束 | 作用 |
| --- | --- |
| `NOT NULL` | 这一列不能为空 |
| `PRIMARY KEY` | 唯一且非空，一行一个身份 |
| `UNIQUE` | 这一列的值不能重复，比如用户名 |
| `CHECK` | 自定义条件，不满足就报错 |
| `DEFAULT` | 不填时使用默认值 |

试着插入一条 201 个字的正文，会看到类似 `CHECK constraint failed` 的错误。这种报错说明约束生效了，是好事。另一种常见错误是 `UNIQUE constraint failed`，通常意味着重复注册或重复插入。

## 7. 事务：要么全做，要么全不做

把 100 元从 A 账户转到 B 账户，需要两步：A 减 100，B 加 100。如果第一步成功、第二步失败，钱就消失了。事务把多条语句打包：

```sql
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE name = 'A';
UPDATE accounts SET balance = balance + 100 WHERE name = 'B';
COMMIT;
```

`COMMIT` 提交，全部生效；中途出错就 `ROLLBACK`，回到事务开始前的状态。SQLite 和 MySQL 都支持事务，这也是数据库比“自己写文件”更可靠的地方。

## 8. SQLite 与 MySQL 怎么选

| | SQLite | MySQL |
| --- | --- | --- |
| 形态 | 一个 `.db` 文件，随程序走 | 独立运行的服务，通过网络连接 |
| 安装 | Python 自带 `sqlite3` 模块 | 需要安装 MySQL Server |
| 账号权限 | 谁拿到文件谁就能读 | 账号、密码、授权可以细分 |
| 并发写入 | 一次只允许一个写入者 | 支持大量并发连接 |
| 类型要求 | 宽松，`TEXT` 能存数字 | 严格，要选 `VARCHAR`、`INT` 等 |
| 适合场景 | 练手、单机工具、手机 App、小网站 | 多人使用的网站、正式后端 |

**结论：学习和小项目先用 SQLite，需要多人同时访问时再换 MySQL。** 本课先走 SQLite 主线（不需要安装任何服务），再花一节把同一件事在 MySQL 里做一遍，你会发现 SQL 语句几乎没变。

## 9. 这一节的小练习

在 `practice.db` 上完成：

1. 查出所有以“小”开头的作者发的留言。
2. 统计一共有多少条留言，以及最早一条的时间。
3. 把小李的留言全部删掉，再查一次确认。

提示：第 2 题用 `COUNT(*)` 和 `MIN(created_at)`，第 3 题先 `SELECT ... WHERE author = '小李'`。

下一节：[Python连接SQLite](2-2%20Python连接SQLite.md)。扩展阅读：[SQLite 官方 SQL 语法](https://www.sqlite.org/lang.html)。
