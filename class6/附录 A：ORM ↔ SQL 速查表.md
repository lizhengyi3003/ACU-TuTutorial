# 附录 A：ORM ↔ SQL 速查表

| ORM                                             | SQL                                                     |
| ----------------------------------------------- | ------------------------------------------------------- |
| `Book.objects.all()`                            | `SELECT * FROM books_book;`                             |
| `Book.objects.get(id=1)`                        | `SELECT * FROM books_book WHERE id = 1;`                |
| `Book.objects.filter(price__gt=80)`             | `SELECT * FROM books_book WHERE price > 80;`            |
| `Book.objects.filter(title__contains='Python')` | `SELECT * FROM books_book WHERE title LIKE '%Python%';` |
| `Book.objects.order_by('-price')[:3]`           | `SELECT * FROM books_book ORDER BY price DESC LIMIT 3;` |
| `Book.objects.filter(price__gt=80).delete()`    | `DELETE FROM books_book WHERE price > 80;`              |



|           | 写法                                                  | 等价 SQL              |
| --------- | ----------------------------------------------------- | --------------------- |
| 等于      | `filter(author=a1)`                                   | `WHERE author_id = ?` |
| 大于/小于 | `filter(price__gt=50)` / `price__lt`                  | `> / <`               |
| 大于等于  | `filter(price__gte=50)`                               | `>=`                  |
| 范围      | `filter(pub_date__range=('2021-01-01','2022-12-31'))` | `BETWEEN`             |
| 包含      | `filter(title__contains='Python')`                    | `LIKE '%Python%'`     |
| 开头/结尾 | `title__startswith` / `title__endswith`               | `LIKE 'Py%' / '%on'`  |
| 在列表中  | `filter(id__in=[1,3,5])`                              | `IN (1,3,5)`          |
| 为空/非空 | `filter(bio__isnull=True)`                            | `IS NULL`             |