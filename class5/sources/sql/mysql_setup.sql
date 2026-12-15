-- 2-3 MySQL 初始化脚本
-- 用途：在 MySQL 里创建练习库、练习账号和 comments 表。
-- 执行方式（三选一）：
--   1) 用 root 登录 mysql 后，执行：source sources/sql/mysql_setup.sql;
--   2) 把本文件内容整段复制粘贴到 mysql> 提示符下；
--   3) cmd 里可以 mysql -u root -p < sources/sql/mysql_setup.sql，PowerShell 不支持这种重定向。
-- 注意：下面的密码是示例，请改成自己的，并且不要提交到 Git。

-- 1. 建库，明确指定 utf8mb4，避免中文乱码
CREATE DATABASE IF NOT EXISTS class5
    DEFAULT CHARACTER SET utf8mb4
    DEFAULT COLLATE utf8mb4_unicode_ci;

-- 2. 建一个只操作本练习库的账号
CREATE USER IF NOT EXISTS 'class5'@'localhost' IDENTIFIED BY 'ChangeMe_2026';
GRANT ALL PRIVILEGES ON class5.* TO 'class5'@'localhost';
FLUSH PRIVILEGES;

-- 3. 切换到练习库
USE class5;

-- 4. 建表：字段含义与 SQLite 版一致，类型要写得更具体
CREATE TABLE IF NOT EXISTS comments (
    id         INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    author     VARCHAR(20)  NOT NULL,
    content    VARCHAR(200) NOT NULL,
    created_at DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_comments_author (author)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 5. 插几条数据，验证中文正常
INSERT INTO comments (author, content) VALUES
    ('小明', '第一条写进 MySQL 的留言'),
    ('小红', '字符集是 utf8mb4');

-- 6. 查看结果
SELECT * FROM comments;

-- 7. 查看账号与授权（可选）
SHOW GRANTS FOR 'class5'@'localhost';
