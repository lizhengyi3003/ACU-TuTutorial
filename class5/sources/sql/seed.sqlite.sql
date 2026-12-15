-- 2-1 示例数据（SQLite）
-- 执行前先跑 schema.sqlite.sql，否则表不存在。
--     python sources/python/run_sql.py sources/sql/seed.sqlite.sql --db data/practice.db

INSERT INTO comments (author, content) VALUES
    ('小明', '第五课报到'),
    ('小红', '我想学习数据库'),
    ('小明', 'SQL 比想象中简单'),
    ('小李', '外键是什么意思'),
    ('小红', '我把留言存进 SQLite 了');
