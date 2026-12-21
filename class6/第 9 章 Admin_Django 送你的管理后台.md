# 第 9 章 Admin：Django 送你的管理后台

**本章目标**：5 分钟拥有一个功能齐全的后台，并完成定制。
**对应官方文档**：https://docs.djangoproject.com/zh-hans/5.1/ref/contrib/admin/

## 9.1 注册模型

编辑 `books/admin.py`：

```python
from django.contrib import admin
from .models import Book, Author, Category


@admin.register(Book)      # 装饰器写法，等价 admin.site.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'price', 'pub_date', 'stock']
    search_fields = ['title', 'author__name']          # 搜索框
    list_filter = ['categories', 'pub_date']           # 右侧过滤器
    list_editable = ['price', 'stock']                 # 列表页直接改价格/库存


admin.site.register(Author)
admin.site.register(Category)
```

## 9.2 创建管理员账号

```bash
python manage.py createsuperuser
```

按提示输入用户名、邮箱（可空）、密码（终端输入时不显示，正常现象）。

>  **图 9-1**：createsuperuser 交互过程

<img src="images/9-1.png" alt="9-1" style="zoom:67%;" />

## 9.3 登录与使用

浏览器打开 http://127.0.0.1:8000/admin/ → 登录 → 看到 Books / Authors / Categories 三组管理：

>  **图 9-2**：admin 后台首页（中文界面。若英文，检查 settings.py：`LANGUAGE_CODE = 'zh-hans'`、`TIME_ZONE = 'Asia/Shanghai'`）

<img src="images/9-2.png" alt="9-2" style="zoom:50%;" />

>  **图 9-3**：图书列表页——搜索框、过滤器、可编辑的价格列全部可见

<img src="images/9-3.png" alt="9-3" style="zoom: 50%;" />

>  **图 9-4**：编辑一本书的表单页（authors 下拉、categories 多选框）

<img src="images/9-4.png" alt="9-4" style="zoom:50%;" />

**在后台加几本书**，刷新前台列表页——数据已同步出现。至此"数据库 → 后台管理 → 前台展示"的完整闭环打通

>  **图 9-5**：本项目全貌示意图：admin 后台写数据 → MySQL 存数据 → 前台列表页读数据

<img src="images/9-5.jpg" alt="9-5" style="zoom: 33%;" />

**练习**：

1. 给 BookAdmin 加 `date_hierarchy = 'pub_date'`（按年份导航）和 `ordering = ['-pub_date']`
2. 给 Author 后台加 `list_display = ['name', 'bio']`