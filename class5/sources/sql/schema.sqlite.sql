-- 2-1 建表脚本（SQLite）
-- 字段与 sources/python/board.py 中的 SCHEMA 保持一致，练习库可以互换使用。
-- 执行方式（在 class5 目录）：
--     python sources/python/run_sql.py sources/sql/schema.sqlite.sql --db data/practice.db

DROP TABLE IF EXISTS comments;

CREATE TABLE comments (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    author     TEXT    NOT NULL,
    content    TEXT    NOT NULL,
    created_at TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
    -- 长度限制写在表上，任何程序写入都要遵守
    CHECK (length(trim(author)) BETWEEN 1 AND 20),
    CHECK (length(trim(content)) BETWEEN 1 AND 200)
);
