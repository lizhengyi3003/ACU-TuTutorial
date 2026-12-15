# Class5 Python基础与数据库

class4 的留言板已经能接收、显示评论，但服务器一重启，数组里的新评论就没了。这一课从 Python 开始，把留言存进数据库，再用图形化工具查看它们，为下一课 Django / FastAPI 做准备。

沿用前几课的学习方式：在 VS Code 阅读代码，在 PowerShell 执行命令，每学一个知识点就改一处、运行一次。先完成 SQLite 主线，再学习 MySQL；SQLite 部分不需要安装数据库服务器。

## 1. 学完能做什么

- 用变量、条件、循环、函数、列表和字典组织 Python 程序。
- 写出建表、增删改查、排序和简单统计的 SQL。
- 用 Python 操作 SQLite，关闭程序后再次读回数据。
- 配置 MySQL 连接，理解服务、数据库、账号与端口。
- 用 DBeaver 或 DB Browser for SQLite 查看表、运行 SQL、导出数据。
- 完成一个可以保存留言的命令行程序。

## 2. 阅读顺序

| 章节 | 内容 | 建议时间 |
| --- | --- | --- |
| [1-1 Python入门与基础语法](1-1%20Python入门与基础语法.md) | 运行代码、类型、输入输出、判断和循环 | 30分钟 |
| [1-2 容器与函数](1-2%20容器与函数.md) | 列表、字典、函数、异常 | 30分钟 |
| [1-3 模块与文件](1-3%20模块与文件.md) | import、路径、JSON、虚拟环境 | 20分钟 |
| [2-1 数据库与SQL](2-1%20数据库与SQL.md) | 关系模型、CRUD、约束、事务 | 35分钟 |
| [2-2 Python连接SQLite](2-2%20Python连接SQLite.md) | 参数化查询、提交与关闭连接 | 30分钟 |
| [2-3 MySQL入门](2-3%20MySQL入门.md) | 安装配置、建库授权、Python连接 | 35分钟 |
| [3-1 数据库管理工具](3-1%20数据库管理工具.md) | DBeaver和DB Browser操作 | 25分钟 |
| [4-1 留言板持久化实战](4-1%20留言板持久化实战.md) | 增删改查、重启验证、连接前后课程 | 35分钟 |
| [课后练习](课后练习.md) | 独立练习与提交要求 | 课后 |
| [参考答案](参考答案.md) | 练习答案与思路说明 | 课后 |
| [后记](后记.md) | 本课小结与下一课预告 | 5分钟 |

完整内容约4小时，可拆为两次上机。若课堂只有2小时，先做1-1、1-2、2-1、2-2和4-1；其余作为课前准备或课后拓展。

## 3. 先运行一个成果

在仓库的 `class5` 目录打开终端。先确认 `python --version` 显示 Python 3.10 或以上，再执行：

```powershell
python sources/python/board.py add "小明" "第五课报到"
python sources/python/board.py list
```

第一条命令创建 `class5/data/comments.db` 并添加一条留言，第二条命令启动另一个 Python 进程读取它。终端会显示数据库的绝对路径，以及包含编号、作者、正文和创建时间的记录。重复添加会生成新的编号。

如果 Windows 中只能使用 `py`，先用 `py -3 --version` 确认版本，并把文中的 `python` 换成 `py -3`。macOS / Linux 通常使用 `python3`，激活虚拟环境后再使用 `python`。

## 4. 文件怎么用

```text
class5/
├── README.md                  课程入口
├── 1-1 ...md 至 4-1 ...md      分章节讲义
├── 课后练习.md / 参考答案.md
├── 后记.md                     本课小结
├── sources/
│   ├── python/                可以直接运行的Python示例
│   └── sql/                   SQLite与MySQL练习脚本
├── tests/                     留言板行为测试
├── requirements-mysql.txt     仅MySQL示例需要的依赖
└── .gitignore                 忽略本地数据库、缓存、虚拟环境
```

学习代码和 SQL 可以提交到 Git。`data/` 是运行后生成的练习数据，不需要提交；数据库密码不要写进代码。示例使用练习库，不连接现有业务库。

## 5. 加入课程仓库

把整个 `class5` 文件夹放到仓库根目录，与 `class1` 至 `class4` 并列。根目录 README 的“第五节”课程说明后可以加上：

```markdown
[第五课讲义与示例](class5/README.md)
```

课程使用 Python 标准库完成 SQLite 主线；MySQL 示例需要单独运行的 MySQL Server。后续章节中的官方链接可用于核对安装界面和 API 细节。
