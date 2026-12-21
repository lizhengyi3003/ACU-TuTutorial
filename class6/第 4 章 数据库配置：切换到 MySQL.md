# 第 4 章 数据库配置：切换到 MySQL

**本章目标**：安装 MySQL 8，把项目数据库从 SQLite 换成 MySQL，体会"改配置不改代码"。
**对应官方文档**：https://docs.djangoproject.com/zh-hans/5.1/ref/databases/#mysql-notes

## 4.1 安装 MySQL 8（Windows）

1. 下载：https://dev.mysql.com/downloads/installer/ → 选 **mysql-installer-community**（完整版，约 300MB）
2. 安装类型选 **Server only**（只装服务端，够用）
3. 配置阶段：
   - 端口默认 **3306** 不改
   - root 密码**设一个你记得住的**，并记下来（教程里用 `your_password` 占位）
   - 字符集选 **utf8mb4**（新版默认即是，老版本要手动选）

>  **图 4-1**：安装选择页

<img src="images/4-1.png" alt="4-1" style="zoom: 50%;" />

>  **图 4-2**：设置 root 密码页面

<img src="images/4-2.png" alt="4-2" style="zoom:50%;" />

4. 验证安装——新开终端：

```bash
# 如果提示 mysql 不是命令，需要把 C:\Program Files\MySQL\MySQL Server 8.x\bin 加入 PATH
mysql -u root -p
Enter password: ********
mysql> SELECT VERSION();
+-----------+
| 8.0.xx    |
+-----------+
```

>  **图 4-3**：mysql 命令行登录成功 + SELECT VERSION() 输出

<img src="images/4-3.png" alt="4-3" style="zoom:50%;" />

## 4.2 建库（关键一步：utf8mb4）

在 mysql 命令行中：

```sql
CREATE DATABASE library DEFAULT CHARSET utf8mb4 COLLATE utf8mb4_unicode_ci;
SHOW DATABASES;   -- 确认 library 出现
```

> ⚠️ **为什么强调 utf8mb4？** 老的 utf8 实际只支持 3 字节，存 emoji 和部分生僻字会直接报错。

>  **图 4-4**：建库语句执行成功 + SHOW DATABASES 结果

<img src="images/4-4.png" alt="4-4" style="zoom:67%;" />

## 4.3 安装 MySQL 驱动

Django 需要 Python 驱动才能连 MySQL，退到虚拟环境终端：

```bash
pip install mysqlclient
```

> **图 4-5**：成功安装 mysqlclient 结果

<img src="images/4-5.png" alt="4-5" style="zoom:67%;" />

> ⚠️ Windows 下若安装报错（缺编译环境），改用 `pip install pymysql`，并在项目 `library/__init__.py` 中加两行：
>
> ```python
> import pymysql
> pymysql.install_as_MySQLdb()
> ```

## 4.4 修改 settings.py

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',   # 换引擎
        'NAME': 'library',                       # 4.2 建的库名
        'USER': 'root',
        'PASSWORD': 'your_password',             # ← 换成你的密码
        'HOST': '127.0.0.1',
        'PORT': '3306',
        'OPTIONS': {'charset': 'utf8mb4'},
    }
}
```

## 4.5 重新迁移：表结构原样搬进 MySQL

```bash
python manage.py migrate
```

输出一连串 OK 后，用 mysql 命令行验证：

```sql
USE library;
SHOW TABLES;
DESC books_book;
```

>  **图 4-6**：SHOW TABLES 结果

<img src="images/4-6.png" alt="4-6" style="zoom: 50%;" />

>  **图 4-7**：DESC books_book 输出，和 SQLite 版字段一致

<img src="images/4-7.png" alt="4-7" style="zoom:67%;" />

再跑一次 `python manage.py shell` 插两本书 → mysql 里 `SELECT * FROM books_book` 能查到。**代码一行没改，数据照样能读写**——这就是 ORM 的回报时刻。

>  **图 4-8**：mysql 命令行中查询到刚才 shell 插入的数据

<img src="images/4-8.png" alt="4-8" style="zoom:67%;" />

## 4.6 安全提醒（好习惯从小养成）

密码不该写死在代码里。简单做法：

```python
import os
'PASSWORD': os.environ.get('DB_PASSWORD', ''),	#从环境变量读取，取不到就为空字符串
```

（运行前 `set DB_PASSWORD=你的密码`，Windows PowerShell 用 `$env:DB_PASSWORD="..."`）

> **图 4-9**：运行前

<img src="images/4-9.png" alt="4-9" style="zoom:67%;" />

**练习**：创建一个仅对 library 库有权限的独立用户，代替 root 连接。