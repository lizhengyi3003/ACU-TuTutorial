# 2-3 MySQL入门

SQLite 够用，但它没有账号体系，也没法让多台电脑同时连。MySQL 是一个独立的数据库服务：它常驻在后台，别人通过网络和账号连过来。这一节把 2-1 的 `comments` 表在 MySQL 里重新建一遍，再用 Python 连上去。

## 1. 服务端与客户端

| 角色 | 是什么 | 课程里的例子 |
| --- | --- | --- |
| 服务端（Server） | 一直在运行、真正存数据的程序 | MySQL Server，监听 `3306` 端口 |
| 客户端（Client） | 连上去发指令的程序 | `mysql` 命令行、DBeaver、PyMySQL/Connector |

SQLite 只有“文件”，没有服务端；MySQL 两者都有。所以后面遇到“连不上”，先想清楚是哪一端的问题：服务没启动、端口不对、账号没权限，还是库不存在。

## 2. 安装与启动

到 [MySQL 官方下载页](https://dev.mysql.com/downloads/installer/)下载 **MySQL Installer for Windows**，选择社区版（Community）。安装时：

1. 产品选择 `Server only` 就够本课使用；想省事可以选 `Developer Default`。
2. `Type and Networking` 保持默认端口 `3306`。
3. `Authentication Method` 用默认的强密码加密方式（MySQL 8 的 `caching_sha2_password`）。
4. 设置 `root` 密码，**记下来**，课程后面要用。
5. `Windows Service` 一栏保持勾选，服务名通常是 `MySQL80`，并勾选开机自启。

安装完成后确认服务在运行：

```powershell
Get-Service MySQL*
```

状态是 `Running` 就没问题。需要手动启停时（要用管理员身份的终端）：`net stop MySQL80` 和 `net start MySQL80`。

安装器一般会把 `mysql.exe` 加进环境变量，直接验证：

```powershell
mysql --version
```

如果提示“无法识别”，到 `C:\Program Files\MySQL\MySQL Server 8.0\bin` 里找 `mysql.exe`，把这个目录加进系统的 PATH，或者用完整路径调用。

## 3. 用命令行登录

```powershell
mysql -u root -p
```

回车后输入安装时设置的 root 密码（输入时不显示字符，这是正常的）。看到 `mysql>` 提示符就登录成功了，此时输入的必须是 SQL，不是 PowerShell 命令。常用元命令：

```sql
SELECT VERSION();          -- 版本
SHOW DATABASES;            -- 有哪些库
USE class5;                -- 切换库
SHOW TABLES;               -- 当前库有哪些表
DESC comments;             -- 表结构
EXIT;                      -- 退出
```

`mysql>` 里每条 SQL 都要以分号结尾，忘了分号会一直显示 `->` 等待续行，补一个 `;` 即可。

## 4. 建库、建账号、授权

练习不要一直用 root。把 [mysql_setup.sql](sources/sql/mysql_setup.sql) 的内容整段粘贴到 `mysql>` 里执行；也可以先登录再执行客户端的 `source` 命令（注意用正斜杠或双反斜杠）：

```sql
source sources/sql/mysql_setup.sql;
```

PowerShell 不支持 `cmd` 里的 `<` 输入重定向，所以网上常见的 `mysql -u root -p < xxx.sql` 在这里会报错，别照抄。

关键在于三件事：

```sql
CREATE DATABASE IF NOT EXISTS class5
    DEFAULT CHARACTER SET utf8mb4
    DEFAULT COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'class5'@'localhost' IDENTIFIED BY 'ChangeMe_2026';
GRANT ALL PRIVILEGES ON class5.* TO 'class5'@'localhost';
FLUSH PRIVILEGES;
```

- **字符集必须写 `utf8mb4`。** MySQL 里那个名字叫 `utf8` 的字符集最多只有 3 字节，存不了 emoji，是历史遗留问题。
- `'class5'@'localhost'` 表示这个账号只能从本机登录。写成 `'%'` 表示任何机器都能连，练习阶段方便，但**不要在有公网 IP 的服务器上这么干**。
- `GRANT ... ON class5.*` 只给这一个库的权限，比 `ON *.*` 安全得多。
- `FLUSH PRIVILEGES` 让授权立即生效。

## 5. 建表：类型要写具体

```sql
USE class5;

CREATE TABLE IF NOT EXISTS comments (
    id         INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    author     VARCHAR(20)  NOT NULL,
    content    VARCHAR(200) NOT NULL,
    created_at DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_comments_author (author)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

和 SQLite 的差别：

| | SQLite | MySQL |
| --- | --- | --- |
| 自增主键 | `INTEGER PRIMARY KEY AUTOINCREMENT` | `INT AUTO_INCREMENT PRIMARY KEY` |
| 字符串 | 一律 `TEXT` | `VARCHAR(n)` 定长上限，`TEXT` 存长文本 |
| 时间 | 存成文本 | `DATETIME` 真正的时间类型 |
| 当前时间 | `datetime('now','localtime')` | `CURRENT_TIMESTAMP` |
| 引擎/字符集 | 无此概念 | `ENGINE=InnoDB`、`CHARSET=utf8mb4` |

`VARCHAR(20)` 里的 20 是**字符数**，不是字节数，一个汉字算一个。给 `author` 建索引是因为后面常按作者筛选，索引让查询更快。

## 6. 用 Python 连接

驱动是第三方包，装在项目虚拟环境里（1-3 已经建过 `.venv`）：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-mysql.txt
```

把账号密码放进环境变量，**不要写死在代码里**：

```powershell
$env:MYSQL_HOST="127.0.0.1"
$env:MYSQL_PORT="3306"
$env:MYSQL_USER="class5"
$env:MYSQL_PASSWORD="ChangeMe_2026"
$env:MYSQL_DATABASE="class5"
```

然后运行示例：

```powershell
.\.venv\Scripts\python.exe sources/python/mysql_demo.py
```

核心代码只有几步：

```python
import mysql.connector

conn = mysql.connector.connect(
    host="127.0.0.1", port=3306,
    user="class5", password="***", database="class5",
    charset="utf8mb4",
)
cursor = conn.cursor()
cursor.execute("INSERT INTO comments (author, content) VALUES (%s, %s)", ("小明", "你好"))
conn.commit()
cursor.execute("SELECT id, author, content FROM comments")
for note_id, author, content in cursor.fetchall():
    print(note_id, author, content)
cursor.close()
conn.close()
```

从 SQLite 迁过来，只需要改三处：

1. 占位符从 `?` 变成 `%s`（即使值是数字也用 `%s`，驱动会处理）。
2. 参数一定传元组，不要用 `%` 拼接字符串。
3. `connect()` 的参数变成 host、port、user、password、database、charset。

想要字典形式的结果，创建游标时加参数：`conn.cursor(dictionary=True)`，之后每行就是 `{"id": 1, ...}`。

## 7. 常见报错

| 错误码/提示 | 含义 | 排查 |
| --- | --- | --- |
| `2003 Can't connect to MySQL server` | 连不上服务 | 服务是否 `Running`、端口是否 3306、防火墙 |
| `1045 Access denied for user` | 账号或密码错 | 密码有没有空格、账号是否 `@localhost` |
| `1049 Unknown database 'class5'` | 库不存在 | 先执行建库语句，或检查 `database=` 拼写 |
| `1146 Table ... doesn't exist` | 表没建或在别的库 | 执行 `USE class5; SHOW TABLES;` 确认 |
| `1064 You have an error in your SQL syntax` | SQL 写错 | 看报错里 `near '...'` 指的位置 |
| 中文变成 `???` | 字符集不一致 | 库、表、连接三处都用 `utf8mb4` |

## 8. 关于密码

三个坏习惯，现在就该改：

- 把密码写进 `.py` 文件再提交到 Git——历史记录里删不干净。
- 用 root 跑业务代码——出问题时影响全库。
- 给账号 `GRANT ALL ON *.*` 并允许 `'%'` 远程登录——等于把门敞开。

课程的做法是用环境变量读取，`.gitignore` 里已经排除了 `.env`。真实项目通常再加一个 `python-dotenv` 从 `.env` 加载，原理一样。

## 9. 动手练习

1. 在 `class5` 库里插入 3 条中文留言，用 `mysql>` 命令行 `SELECT` 出来，确认没有乱码。
2. 改一段 Python 代码，让 `SELECT` 结果按 `created_at` 倒序，只取 5 条。
3. 故意把密码改错，记录下报错码，再改回来。能认出 `1045` 比背概念有用。

下一节：[数据库管理工具](3-1%20数据库管理工具.md)。扩展阅读：[MySQL 8.0 参考手册](https://dev.mysql.com/doc/refman/8.0/en/)。
