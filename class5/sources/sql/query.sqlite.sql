-- 2-1 常用查询（SQLite）
-- 执行方式（在 class5 目录，先把 schema 和 seed 跑一遍）：
--     python sources/python/run_sql.py sources/sql/query.sqlite.sql --db data/practice.db
-- run_sql.py 会把 SELECT 的结果直接打印出来。

-- 1. 查全部，按编号从小到大
SELECT id, author, content, created_at FROM comments ORDER BY id;

-- 2. 只要部分列，并给列起别名
SELECT author AS 作者, content AS 正文 FROM comments;

-- 3. 条件筛选：某个作者的留言
SELECT id, author, content FROM comments WHERE author = '小明';

-- 4. 模糊匹配：正文里含“SQL”的留言
SELECT id, author, content FROM comments WHERE content LIKE '%SQL%';

-- 5. 排序 + 限制条数：最新的三条
SELECT id, author, content, created_at
FROM comments
ORDER BY id DESC
LIMIT 3;

-- 6. 统计：每位作者发了几条
SELECT author, COUNT(*) AS total
FROM comments
GROUP BY author
ORDER BY total DESC, author;

-- 7. 修改：把编号 1 的正文换掉（执行后数据真的变了）
UPDATE comments SET content = '第五课报到（已修改）' WHERE id = 1;

-- 8. 删除：删掉编号 5 的留言
DELETE FROM comments WHERE id = 5;

-- 9. 再看一眼剩下什么
SELECT id, author, content FROM comments ORDER BY id;
