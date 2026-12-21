# 第 2 章 第一个 Django 项目

**本章目标**：创建项目、看懂目录结构、启动服务器、写第一个页面、理解 MTV。
**对应官方文档**：https://docs.djangoproject.com/zh-hans/5.1/intro/tutorial01/

## 2.1 创建虚拟环境并安装 Django

> 💡 **为什么要虚拟环境？** 每个项目的依赖互相隔离，**避免"项目 A 要 Django 4，项目 B 要 Django 5"的冲突。**这是 Python 开发的标准姿势。

```bash
cd D:\projects

# 创建虚拟环境（会在当前目录生成 venv 文件夹）
python -m venv venv

# 激活虚拟环境
# Windows (cmd):
venv\Scripts\activate
# Windows (PowerShell):
# venv\Scripts\Activate.ps1
# macOS / Linux:
# source venv/bin/activate
```

激活成功的标志：命令行提示符前面多了 `(venv)`。

>  **图 2-1**：激活虚拟环境
>
>  ![2-1](images/2-1.png)

```bash
# 安装 Django（此时装进了 venv，不污染全局）
pip install django

# 验证安装
python -m django --version
```

## 2.2 创建项目

```bash
django-admin startproject library
cd library
```

此时 `D:\projects\library` 结构如下（用 `tree /f` 或编辑器侧栏查看）：

```
library/
├── manage.py            # 项目管理工具（你以后最常用的文件）
└── library/             # 与项目同名的配置目录
    ├── __init__.py      # 空文件，标记这是一个 Python 包
    ├── settings.py      # ★ 全局配置：数据库、应用注册、时区……
    ├── urls.py          # ★ 全局路由：URL 和视图的"总开关"
    ├── asgi.py / wsgi.py# 部署时用的服务器入口（现在不用管）
```

>  **图 2-2**：VS Code 侧栏中的项目目录结构
>
>  ![2-2](images/2-2.png)

## 2.3 启动开发服务器

```bash
python manage.py runserver
```

**预期输出**：

```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

浏览器打开 http://127.0.0.1:8000/ ，看到**小火箭欢迎页**——恭喜，项目跑起来了！

>  **图 2-3**：浏览器中的 Django 小火箭欢迎页
>
>  ![2-3](images/2-3.png)

> ⚠️ **新手必知**：`runserver` 是开发服务器，代码保存后会自动重启，但不能用于正式上线（第 12 章讲部署）。

## 2.4 创建第一个应用（App）

Django 的项目=容器，应用=功能模块。一个项目可包含多个应用（图书、借阅记录、用户……）。

**新开一个终端**（原终端保持服务器运行，或在服务器终端按 `Ctrl+C` 停止后再操作，推荐前者）：

```bash
python manage.py startapp books
```

新目录 `books/` 结构：

```
books/
├── __init__.py
├── admin.py       # 第 9 章注册后台用
├── apps.py        # 应用配置
├── migrations/    # 存放迁移文件（第 3 章重点）
│   └── __init__.py
├── models.py      # ★ 定义数据表（第 3 章重点）
├── tests.py       # 写测试用例
└── views.py       # ★ 处理请求的业务逻辑
```

## 2.5 注册应用（新手最容易漏的一步！）

编辑 `library/settings.py`，找到 `INSTALLED_APPS`，在列表末尾**加一行**：

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'books',          # ← 新增这一行
]
```

>  **图 2-4**：settings.py 中 INSTALLED_APPS 代码块

![2-4](images/2-4.png)

> ⚠️ **强调**：忘记注册应用 → 第 3 章迁移时会提示 `App 'books' could not be found`

## 2.6 第一个视图：Hello 图书馆

编辑 `books/views.py`：

```python
from django.http import HttpResponse


def index(request):
    return HttpResponse("Hello, 图书馆! 这是我的第一个 Django 页面。")
```

**解读**：

- Django 收到请求 → 调用一个函数处理 → 函数返回响应。这个函数就叫**视图（View）**
- 参数 `request` 是封装了本次请求所有信息（URL、参数、Cookie……）的对象
- 返回值必须是 `HttpResponse` 对象

## 2.7 配置路由：把 URL 接到视图上

**第一步**：在 `books/` 下新建文件 `urls.py`（应用级路由）：

```python
from django.urls import path
from . import views

urlpatterns = [
    path('1\', views.index, name='design'),
]
```

**第二步**：把应用路由"挂"到项目总路由上。编辑 `library/urls.py`：

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/', include('books.urls')),   # ← 新增：books/ 开头的请求交给 books 应用处理
]
```

> 请求流转过程：`浏览器 /books/ → 项目urls → books/urls → views.index`

保存后浏览器访问 http://127.0.0.1:8000/books/ ，看到 Hello 页面。

>  **图 2-5**：浏览器中的 Hello 图书馆页面

![2-5](images/2-5.png)

**为什么路由分两级？** 项目大以后路由会有几百条，按应用拆开才不会乱成一锅粥。

## 2.8 MTV 模式：Django 的世界观

>  **图 2-6**：MTV 模式示意图
>
>  <img src="images/2-6.png" alt="2-6" style="zoom: 67%;" />

| MTV           | 职责                             | 对应文件          |
| ------------- | -------------------------------- | ----------------- |
| Model 模型    | 定义数据结构，负责和数据库打交道 | `models.py`       |
| Template 模板 | 页面长什么样（HTML）             | `templates/` 目录 |
| View 视图     | 中间人：取数据、调模板、返回响应 | `views.py`        |

> 💡 和经典 MVC 的区别：Django 的 View 更像 MVC 的 Controller，Template 对应 MVC 的 View。不必纠结名词，记住"Django 自己叫 MTV"即可。

**练习**：

1. 再加一条路由 `path('about/', views.about)`，视图返回一段自我介绍
2. 思考：访问 http://127.0.0.1:8000/ （不带 books/）会发生什么？为什么？