# 第 7 章 View + Template：把数据给用户看

**本章目标**：用模板渲染图书列表页，实现模板继承和静态文件。
**对应官方文档**：https://docs.djangoproject.com/zh-hans/5.1/intro/tutorial03/

## 7.1 Django 怎么找模板

Django 默认在每个应用的 `templates/` 目录下找模板。**规范做法**：再套一层应用名目录，避免多个应用模板重名冲突：

```
books/
└── templates/
    └── books/          # ← 必须再套一层
        ├── base.html
        └── book_list.html
```

`settings.py` 确认（默认已开）：

```python
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'APP_DIRS': True,   # ← 就是它在应用目录里找模板
        ...
    },
]
```

>  **图 7-1**：books 目录树

![7-1](images/7-1.png)

## 7.2 基础模板：base.html

新建 `books/templates/books/base.html`（先用极简样式，重点在结构）：

```html
<!DOCTYPE html>
<html lang="zh">
<head>
    <meta charset="utf-8">
    <title>{% block title %}图书馆{% endblock %}</title>
    <style>
        body { font-family: sans-serif; max-width: 800px; margin: 40px auto; }
        table { border-collapse: collapse; width: 100%; }
        th, td { border: 1px solid #ccc; padding: 8px 12px; text-align: left; }
        th { background: #f5f5f5; }
        .nav a { margin-right: 16px; }
    </style>
</head>
<body>
    <nav class="nav">
        <a href="{% url 'books:index' %}">首页</a>
        <a href="{% url 'admin:index' %}">后台</a>
    </nav>
    <h1>📚 图书管理系统</h1>
    {% block content %}{% endblock %}
</body>
</html>
```

**两个模板语法点**：

- `{% block xxx %}...{% endblock %}`：留"插槽"给子模板填内容
- `{% url 'books:index' %}`：反查路由生成链接（改 URL 不用改 HTML）

## 7.3 列表页模板

新建 `books/templates/books/book_list.html`：

```html
{% extends 'books/base.html' %}

{% block title %}图书列表{% endblock %}

{% block content %}
<h2>图书列表（共 {{ books|length }} 本）</h2>
<table>
    <tr>
        <th>书名</th><th>作者</th><th>价格</th><th>出版日期</th><th>库存</th>
    </tr>
    {% for book in books %}
    <tr>
        <td>{{ book.title }}</td>
        <td>{{ book.author.name }}</td>
        <td>¥{{ book.price|floatformat:2 }}</td>
        <td>{{ book.pub_date|date:'Y-m-d' }}</td>
        <td>
            {% if book.stock > 0 %}
                {{ book.stock }}
            {% else %}
                <span style="color:red">缺货</span>
            {% endif %}
        </td>
    </tr>
    {% empty %}
    <tr><td colspan="5">书架空空如也，快去后台添加图书吧</td></tr>
    {% endfor %}
</table>
{% endblock %}
```

**模板语法速查**（教程中做成表格）：

| 语法                                       | 作用                  |
| ------------------------------------------ | --------------------- |
| `{{ 变量 }}`                               | 输出变量值            |
| `{{ book.price\|floatformat:2 }}`          | 过滤器：保留 2 位小数 |
| `{{ book.pub_date\|date:'Y-m-d' }}`        | 过滤器：日期格式化    |
| `{% for x in 列表 %}...{% endfor %}`       | 循环                  |
| `{% empty %}`                              | 循环体为空时的兜底    |
| `{% if 条件 %}...{% else %}...{% endif %}` | 条件判断              |
| `{% extends '...' %}` / `{% block %}`      | 模板继承              |

## 7.4 视图：查数据交给模板

编辑 `books/views.py`：

```python
from django.shortcuts import render
from .models import Book


def book_list(request):
    books = Book.objects.select_related('author').order_by('-pub_date')
    return render(request, 'books/book_list.html', {'books': books})
```

- `render(request, 模板路径, 上下文字典)`：取数据 → 渲染 → 返回 HTML 的三合一
- `select_related('author')`：一次 JOIN 带出作者，避免循环里每本书查一次库（N+1 问题）

## 7.5 更新路由并验证

`books/urls.py` 改为：

```python
from django.urls import path
from . import views

app_name = 'books'   # 命名空间，配合 {% url 'books:index' %}

urlpatterns = [
    path('',views.book_list, name="index"
]
```

浏览器访问 http://127.0.0.1:8000/books/ —— 看到带样式的图书表格！

>  **图 7-2**：浏览器中的图书列表页（有数据的样子）

<img src="images/7-2.png" alt="7-2" style="zoom: 50%;" />

>  **图 7-3**：无数据时的 empty 兜底效果

<img src="images/7-3.png" alt="7-3" style="zoom:50%;" />

## 7.6 静态文件（CSS/JS 放哪）

1. 建目录 `books/static/books/style.css`（同样是"应用名再套一层"）
2. 把 base.html 里的 `<style>` 剪切进 style.css
3. base.html 顶部加载：

```html
{% load static %}
<link rel="stylesheet" href="{% static 'books/style.css' %}">
```

>  **图 7-4**：调整后的目录树 + 浏览器刷新后样式依旧（Network 面板能看到 style.css 200）

<img src="images/7-4.png" alt="7-4" style="zoom: 67%;" />



<img src="images/7-5.png" alt="7-5" style="zoom:67%;" />

>  💡 `collectstatic` 是部署时收集静态文件的命令，第 12 章再提。

**练习**：

1. 给列表加搜索框（本章先留壳，第 8 章用表单完善）：base.html 导航栏加 `<a href="#">搜索</a>`
2. 用过滤器把价格高于 100 的行标红（`{% if %}` 练习）