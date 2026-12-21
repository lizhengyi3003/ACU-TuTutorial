# 第 6 章 QuerySet：数据的增删改查全解

**本章目标**：把 QuerySet API 用熟，覆盖日常 95% 的查询场景。
**对应官方文档**：https://docs.djangoproject.com/zh-hans/5.1/topics/db/queries/

## 6.1 QuerySet 是什么

`filter()`/`all()` 返回的不是列表，而是**QuerySet**——一个"懒惰"的查询集合：

- **链式调用**：`Book.objects.filter(price__gt=50).order_by('-pub_date')[:5]`
- **惰性求值**：定义时不查库，真正取数据（迭代、len()、切片）时才执行 SQL
- 打印对应 SQL（调试神器）：

```python
>>> qs = Book.objects.filter(price__gt=50)
>>> str(qs.query)      # 看看 Django 生成了什么 SQL
'SELECT ... FROM "books_book" WHERE "books_book"."price" > 50'
```

>  **图 6-1**：str(qs.query) 输出

<img src="images/6-1.png" alt="6-1" style="zoom:67%;" />

## 6.2 增：三种姿势

```python
# ① create 一步到位
Book.objects.create(title='...', author=a1, ...)

# ② 先构造后 save（能拿到对象改字段再存）
b = Book(title='...'); b.author = a1; b.save()

# ③ 批量插入（数据多时快得多）
Book.objects.bulk_create([
    Book(title='书1', author=a1, ...),
    Book(title='书2', author=a1, ...),
])
```

## 6.3 查：字段条件速查表（双下划线魔法）

| 条件      | 写法                                                  | 等价 SQL              |
| --------- | ----------------------------------------------------- | --------------------- |
| 等于      | `filter(author=a1)`                                   | `WHERE author_id = ?` |
| 大于/小于 | `filter(price__gt=50)` / `price__lt`                  | `> / <`               |
| 大于等于  | `filter(price__gte=50)`                               | `>=`                  |
| 范围      | `filter(pub_date__range=('2021-01-01','2022-12-31'))` | `BETWEEN`             |
| 包含      | `filter(title__contains='Python')`                    | `LIKE '%Python%'`     |
| 开头/结尾 | `title__startswith` / `title__endswith`               | `LIKE 'Py%' / '%on'`  |
| 在列表中  | `filter(id__in=[1,3,5])`                              | `IN (1,3,5)`          |
| 为空/非空 | `filter(bio__isnull=True)`                            | `IS NULL`             |

> 💡 大小写不敏感版本把 contains 换成 icontains 即可。

## 6.4 查：排序、切片、去重、计数

```python
Book.objects.order_by('-price')             # 价格降序（- 表示倒序）
Book.objects.order_by('author', '-price')   # 多字段排序
Book.objects.all()[:5]                      # 前 5 条
Book.objects.filter(price__gt=50).count()   # 数量
Book.objects.filter(author=a1).exists()     # 是否存在（比 count 更高效）
Book.objects.filter(...).distinct()         # 去重
```

## 6.5 改与删

```python
# 改：单条
b = Book.objects.get(id=1)
b.price = 99
b.save()

# 改：批量（一条 UPDATE，不走 save）
Book.objects.filter(author=a1).update(stock=0)

# 删：批量 / 单条
Book.objects.filter(stock=0).delete()
Book.objects.get(id=3).delete()
```

> ⚠️ `get()` 在找不到/找到多条时会抛异常，所以"可能不存在"的场景用 `filter().first()`：
>
> ```python
> b = Book.objects.filter(title='不存在的书').first()   # 找不到返回 None
> ```

## 6.6 只取部分字段与聚合

```python
# 只要两列（返回字典列表，省流量）
Book.objects.values('title', 'price')

# 聚合：最贵、平均价、总数
>>> from django.db.models import Max, Avg, Count
>>> Book.objects.aggregate(Max('price'), Avg('price'))
{'price__max': Decimal('139.00'), 'price__avg': 95.33}

# 分组统计：每个作者几本书
>>> a1.book_set.aggregate(Count('id'))
{'id__count': 1}
```

>  **图 6-2**：aggregate 与分组统计的 shell 会话

<img src="images/6-2.png" alt="6-2" style="zoom:67%;" />

## 6.7 原生 SQL 逃生通道

ORM 覆盖不到的复杂查询，允许写原生 SQL：

```python
# 方式一：raw() 返回模型对象
books = Book.objects.raw('SELECT * FROM books_book WHERE price > %s', [80])

# 方式二：直接拿游标（适合聚合/多表）
from django.db import connection
with connection.cursor() as cur:
    cur.execute('SELECT author_id, COUNT(*) FROM books_book GROUP BY author_id')
    rows = cur.fetchall()
```

> 💡 ：**永远用参数占位 %s，不要字符串拼接**——拼 SQL 就是注入漏洞的来源。呼应第 1 章埋的伏笔。

**练习**：

1. 查出每个分类下的图书数量（分组统计）
2. 查询 2021 年出版、价格低于 100 的书，按价格降序
3. 用 `str(qs.query)` 验证你的 ORM 写法生成的 SQL

**参考官方文档**：

- QuerySet API 参考：https://docs.djangoproject.com/zh-hans/5.1/ref/models/querysets/
- 聚合：https://docs.djangoproject.com/zh-hans/5.1/topics/db/aggregation/