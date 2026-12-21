# 第 8 章 Form：让用户写入数据库

**本章目标**：用 ModelForm 实现"新增图书 / 编辑图书"页面，理解 CSRF 与数据校验。
**对应官方文档**：https://docs.djangoproject.com/zh-hans/5.1/topics/forms/modelforms/

## 8.1 为什么不用裸 request.POST

自己从 `request.POST` 里取值存库，要手写校验（价格是不是数字？书名会不会超 100 字？），还容易写出注入漏洞。Django 的 Form 类把**校验 + 生成 HTML + 存库**全包了。

## 8.2 定义 ModelForm

新建 `books/forms.py`：

```python
from django import forms
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'price', 'pub_date', 'stock', 'categories']
        widgets = {
            'pub_date': forms.DateInput(attrs={'type': 'date'}),  # 浏览器日期选择器
        }
```

> 💡 `fields = '__all__'` 图省事但不安全——显式列出字段，防止以后加了敏感字段被意外暴露。

## 8.3 新增图书：视图 + 模板 + 路由

**视图**（`views.py` 追加）：

```python
from django.shortcuts import redirect
from django.contrib import messages
from .forms import BookForm


def book_create(request):
    if request.method == 'POST':          # 用户提交了表单
        form = BookForm(request.POST)
        if form.is_valid():               # 校验通过
            form.save()                   # 直接存库！
            messages.success(request, '图书添加成功')
            return redirect('books:index')  # 重定向，防止刷新重复提交
    else:                                 # 首次访问，给空表单
        form = BookForm()
    return render(request, 'books/book_form.html', {'form': form})
```

**模板**（`books/templates/books/book_form.html`，新增和编辑共用）：

```html
{% extends 'books/base.html' %}
{% block title %}{{ action }}图书{% endblock %}
{% block content %}
<h2>{{ action }}图书</h2>

<form method="post">
    {% csrf_token %}
    {{ form.as_p }}          {# 每个字段包一层 <p>，快速出原型 #}
    <button type="submit">保存</button>
    <a href="{% url 'books:index' %}">返回</a>
</form>
{% endblock %}
```

**路由**（`books/urls.py` 追加）：

```python
    path('book/new/', views.book_create, name='book_create'),
```

**列表页加个入口**（book_list.html 的表格上方）：

```html
<p><a href="{% url 'books:book_create' %}">＋ 添加新书</a></p>
```

>  **图 8-1**：浏览器中的"添加图书"表单页（日期控件、下拉框可见）

<img src="images/8-1.png" alt="8-1" style="zoom: 50%;" />

>  **图 8-2**：填写表单提交后的列表页，顶部绿色"图书添加成功"提示

<img src="images/8-2.png" alt="8-2" style="zoom:50%;" />

>  **图 8-3**：books_book 出现了新行

<img src="images/8-3.png" alt="8-3" style="zoom:67%;" />

## 8.4 理解 CSRF（表单里的隐形保险）

`{% csrf_token %}` 生成的隐藏字段，用于确认"这个 POST 确实来自我们自己的页面"，防跨站请求伪造。**漏写它会直接 403**

>  **图 8-4**：删除 csrf_token 后提交表单出现的 403 CSRF 报错页

<img src="images/8-4.png" alt="8-4" style="zoom: 50%;" />

## 8.5 校验失败怎么办

价格填 `-5` 或书名留空再提交——Django 会带着错误信息重新渲染表单：

>  **图 8-5**：表单字段下方的错误提示

<img src="images/8-5.png" alt="8-5" style="zoom:67%;" />

自定义校验示例（forms.py 里加）：

```python
    def clean_price(self):
        price = self.cleaned_data['price']
        if price <= 0:
            raise forms.ValidationError('价格必须大于 0')
        return price
```

## 8.6 编辑图书（同一模板复用）

视图：

```python
def book_update(request, pk):
    book = Book.objects.get(pk=pk)          # 先从库里取出这条记录
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)   # instance：更新而非新建
        if form.is_valid():
            form.save()
            return redirect('books:index')
    else:
        form = BookForm(instance=book)      # 预填旧数据
    return render(request, 'books/book_form.html', {'form': form, 'action': '编辑'})
```

路由 + 列表页每行加"编辑"链接：

```python
    path('book/<int:pk>/edit/', views.book_update, name='book_update'),
```

```html
<td><a href="{% url 'books:book_update' book.id %}">编辑</a></td>
```

>  **图 8-6**：编辑页

<img src="images/8-6.png" alt="8-6" style="zoom:67%;" />

**练习**：

1. 给书名加"非空且长度 ≥ 2"的 clean 校验
2. 思考：`redirect('books:index')` 能换成 `render(...)` 吗？会发生什么问题？