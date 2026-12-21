# 第 3 章 Model：用 Python 类定义数据表

**本章目标**：理解 ORM，定义 Book 模型，完成第一次迁移，亲眼看到自动生成的表。
**对应官方文档**：https://docs.djangoproject.com/zh-hans/5.1/intro/tutorial02/ 和 https://docs.djangoproject.com/zh-hans/5.1/topics/db/models/

## 3.1 ORM 的核心思想

一句话：**一个 Python 类 = 一张表；一个类属性 = 一个字段；一个对象 = 一行数据。**

| 你写 Python                         | Django 帮你做                            |
| ----------------------------------- | ---------------------------------------- |
| 定义 `class Book(models.Model)`     | 自动建表                                 |
| `Book.objects.filter(price__gt=50)` | 自动翻译成 `SELECT ... WHERE price > 50` |
| 换数据库改一行配置                  | SQL 方言自动适配                         |

## 3.2 定义 Book 模型

编辑 `books/models.py`：

```python
from django.db import models


class Book(models.Model):
    title = models.CharField('书名', max_length=100)
    author = models.CharField('作者', max_length=50)
    price = models.DecimalField('价格', max_digits=7, decimal_places=2)
    pub_date = models.DateField('出版日期')

    def __str__(self):
        return self.title
```

**逐行解读**：

| 代码                                           | 含义                                       | 对应数据库                         |
| ---------------------------------------------- | ------------------------------------------ | ---------------------------------- |
| `class Book(models.Model)`                     | 继承 models.Model，Django 才会管它         | 生成表 `books_book`（应用名_类名） |
| `CharField(max_length=100)`                    | 变长字符串，必填 max_length                | `VARCHAR(100)`                     |
| `DecimalField(max_digits=7, decimal_places=2)` | 精确小数（钱必须用它，浮点会算错账）       | `DECIMAL(7,2)`                     |
| `DateField()`                                  | 日期                                       | `DATE`                             |
| `'书名'` 第一个位置参数                        | verbose_name，后台和表单里显示的中文名     | —                                  |
| `__str__`                                      | 打印对象时显示书名而不是 `Book object (1)` | —                                  |

> 💡 **注意**：`id` 主键没写：Django 自动加了 `id INTEGER PRIMARY KEY AUTOINCREMENT`。

## 3.3 两条迁移命令（本章核心）

Django 用"迁移"管理表结构的版本变化，固定两步：

**第一步：生成迁移文件（写施工图纸）**

```bash
python manage.py makemigrations books
```

**预期输出**：

```
Migrations for 'books':
  books\migrations\0001_initial.py
    - Create model Book
```

打开 `books/migrations/0001_initial.py` 看看——这是 Django 根据 Model 自动生成的"建表计划"。

>  **图 3-1**：0001_initial.py 文件内容

<img src="images/3-1.png" alt="3-1" style="zoom: 67%;" />

**第二步：执行迁移（开工建表）**

```bash
python manage.py migrate
```

**预期输出**：

```
Applying books.0001_initial... OK
```

（首次运行还会顺带建好 Django 自带的用户表、会话表等，输出一长串 OK，属正常。）

>  **图 3-2**：migrate 的完整输出

<img src="images/3-2.png" alt="3-2" style="zoom: 50%;" />

>  **图 3-3**：DB Browser 打开 `db.sqlite3`

<img src="images/3-3.png" alt="3-3" style="zoom:67%;" />

**用 DB Browser 打开项目根目录的 `db.sqlite3`**：能看到 `books_book` 表已生成，字段和我们定义的一致（加上自动的 id 主键）。

> ⚠️ **注意**：改了 models.py → 必须 `makemigrations` + `migrate`，数据库才会变。报 `no such table` 十有八九是忘了这步。

## 3.4 修改模型：加一个字段（体验完整流程）

给 Book 加"库存数量"字段：

```python
    stock = models.PositiveIntegerField('库存', default=0)
```

再次执行两步迁移：

```bash
python manage.py makemigrations books
python manage.py migrate
```

>  **图 3-4**：迁移输出 + DB Browser 中 books_book 表出现 stock 列

<img src="images/3-4.png" alt="3-4" style="zoom:67%;" />

> 💡 如果加字段时不给 `default` 且表里已有数据，Django 会交互式问你两个问题（选 1 再输入默认值即可）

## 3.5 Django Shell 里玩 ORM（不用写网页也能操作数据）

```bash
python manage.py shell
```

进入交互式环境，逐条执行：

```python
>>> from books.models import Book

# 增：方式一
>>> b = Book(title='Python编程：从入门到实践', author='埃里克·马瑟斯',
...          price=89.00, pub_date='2021-05-01', stock=10)
>>> b.save()

# 增：方式二（一步到位）
>>> Book.objects.create(title='Django 企业级开发实战', author='刘江',
...                     price=79.00, pub_date='2022-08-15', stock=5)

# 查：全部
>>> Book.objects.all()
<QuerySet [<Book: Python编程：从入门到实践>, <Book: Django 企业级开发实战>]>

# 查：单个
>>> Book.objects.get(id=1)
<Book: Python编程：从入门到实践>

# 查：条件过滤
>>> Book.objects.filter(price__gt=80)
<QuerySet [<Book: Python编程：从入门到实践>]>

# 改
>>> b = Book.objects.get(id=1)
>>> b.price = 79.00
>>> b.save()

# 删
>>> Book.objects.filter(id=2).delete()
(1, {'books.Book': 1})
```

>  **图 3-5**：shell 会话截图

<img src="images/3-5.png" alt="3-5" style="zoom:50%;" />

>  **图 3-6**：shell 操作后 DB Browser 中 books_book 表的数据

<img src="images/3-6.png" alt="3-6" style="zoom: 67%;" />

**ORM ↔ SQL 对照表**（教程必备工具页）：

| ORM                                             | SQL                                                     |
| ----------------------------------------------- | ------------------------------------------------------- |
| `Book.objects.all()`                            | `SELECT * FROM books_book;`                             |
| `Book.objects.get(id=1)`                        | `SELECT * FROM books_book WHERE id = 1;`                |
| `Book.objects.filter(price__gt=80)`             | `SELECT * FROM books_book WHERE price > 80;`            |
| `Book.objects.filter(title__contains='Python')` | `SELECT * FROM books_book WHERE title LIKE '%Python%';` |
| `Book.objects.order_by('-price')[:3]`           | `SELECT * FROM books_book ORDER BY price DESC LIMIT 3;` |
| `Book.objects.filter(price__gt=80).delete()`    | `DELETE FROM books_book WHERE price > 80;`              |

## 3.6 本章小结

- Model = 表；改 Model 必走 `makemigrations` + `migrate`
- `objects` 是模型的管理器，几乎所有查询从它出发
- `filter()` 返回 QuerySet（可继续链式调用），`get()` 返回单个对象（找不到会抛异常）

**练习**：

1. 加一个 `isbn` 字段（CharField, max_length=13, unique=True）
2. 在 shell 中查询书名包含"Django"的书

**参考官方文档**：

- 迁移详解：https://docs.djangoproject.com/zh-hans/5.1/topics/migrations/
- 查询操作：https://docs.djangoproject.com/zh-hans/5.1/ref/models/querysets/

---

# 