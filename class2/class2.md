## 一. 常用网站

### 1. 阿里巴巴矢量图标库

国内最大的**免费图标素材库**加上**在线图标管理工具**. 前端做页面时, 要用的图标从这里找, 然后通过「项目」打包成字体或 SVG, 直接引进代码里使用. 
- 网址: [iconfont-阿里巴巴矢量图标库](https://www.iconfont.cn/)
- 它解决的是前端一个很实际的痛点：**图标用什么格式放**. 直接用 PNG/JPG 图片做图标, 缩放会糊, 改颜色要重新切图, hover 变色也没法做

前端页面的字体图标都可以在上面获取(具体用法在前端教程可能会有说明, 或者问一下AI)
![2-1.png](images_class2/2-1.png)



### 2. GitHub

GitHub是一个**基于 Git 的代码托管平台**, 它把本地的代码仓库放到云端, 让多个人能在同一个项目上协作开发、交流想法, 并且留下了完整的修改历史, 是全球最大的代码托管平台

网页链接: https://github.com/ <font color = 'cyan'>(可能存在网络问题)</font>

注册:![2-2.png](images_class2/2-2.png)

填写右边的信息![2-3.png](images_class2/2-3.png)

登录进去后的页面
![2-4.png](images_class2/2-4.png)



### 3. Gitee(码云), GitCode

国内版的GitHub, 和GitHub功能基本一致, 不再赘述

Gitee网页链接: [https://gitee.com](https://gitee.com/)
GitCode网页链接: [https://gitcode.com](https://gitcode.com/)




## 二. 常用工具

### 1. 截图工具

#### (1) Snipaste

<img src="images_class2/2-5.png" alt="2-5.png" width="128">

这是一款强大的截图软件, Snipaste的名字其实拆开就是它的核心功能: **Snip(截图) + Paste(贴图)**

使用**F1键**可以将屏幕截图的图片贴在屏幕上, 还可以体验画箭头, 输入文本等, 这两节课的教程的图片都是靠这个软件截取并修饰的
![2-6.png](images_class2/2-6.png)

下载链接: [https://zh.snipaste.com/](https://zh.snipaste.com/)

![2-7.png](images_class2/2-7.png)

下载完后解压缩, 双击这个: 
![2-8.png](images_class2/2-8.png)

软件就会在电脑右下角的托盘运行, 这时候你就可以按下快捷键截图了, 更多高级功能慢慢探索~~
![2-9.png](images_class2/2-9.png)



#### (2)PixPin

<img src="images_class2/2-10.png" alt="2-10.png" width="124">

这是一款可以和Snipaste相媲美的截图软件, 它在几乎保留了Snipaste的功能之外还有一个更加强大的功能: **截取长图**

按下**Ctrl +1**, 框选所选区域后, 再按下**L**, 就进入截长图模式
![2-11.png](images_class2/2-11.png)

下载链接: [https://pixpin.com/zh-hans/](https://pixpin.com/zh-hans/)

点击 "立即下载" 就自动下载了, 安装过程很简单



### 2. Markdown笔记工具

#### (1) Obsidian

<img src="images_class2/2-12.png" alt="2-12.png" width="118">

Obsidian是专门写md文件的Markdown编辑器 (Markdown扩展名是.md, **这届的教程全部采用md文件编写**) , 因为md是程序员量身定制的知识管理系统, 所以每一位开发者在做项目时都有必要掌握md的基本使用方式
例如:  
- 在一段文字的两端加上两个\*表示斜体字:   \*这是斜体字\*   ---渲染结果-->   *这是斜体字*
还有更多语法可以参考下面两个网页教程: 
- 菜鸟教程:[Markdown 教程 | 菜鸟教程](https://www.runoob.com/markdown/md-tutorial.html)
- Github一个网站: [Markdown 基本要素](https://shd101wyy.github.io/markdown-preview-enhanced/#/zh-cn/markdown-basics) <font color = 'cyan'>(可能存在网络问题)</font>

软件下载链接: [https://obsidian.md/](https://obsidian.md/) <font color = 'cyan'>(可能存在网络问题)</font>

![2-13.png](images_class2/2-13.png)

![2-14.png](images_class2/2-14.png)

安装完成后, 刚进入时是这个页面, 可以选择**快速开始**, 也可以先在指定目录下创建一个笔记仓库![2-15.png](images_class2/2-15.png)

点击新建笔记就可以创建一个扩展名为md的文件了, 这时候就可以写笔记了![2-16.png](images_class2/2-16.png)



#### (2) Typora

![2-17.png](images_class2/2-17.png)

这是一个老牌md软件, 需要付费(约89块), 服从买断制, 就是一次付费永久使用, 但是它的生态成熟, 目前很多人都在用, 口碑不错

下载链接: [Typora 官方中文站](https://typoraio.cn/)

(没怎么用过, 具体怎么使用我觉得应该和Obsidian差不多hhh)



#### (3)VS Code

这次又回到VSCode了, 主要是因为它的插件生态实在太庞大了, 它内置了md的各种功能插件, 这里分享一些md相关的插件(**其他md相关插件可以自行探索**): 

1. **Markdown All in One**![2-18.png](images_class2/2-18.png)是VS Code的**综合**插件: 它提供快捷键, 自动生成目录, 列表自动补全与格式化等功能, 大幅提升Markdown写作效率

2. **Markdown Preview Enhanced**![2-19.png](images_class2/2-19.png)是VS Code的**预览增强**插件: 它支持Mermaid图表与LaTeX公式渲染, 提供滚动同步, 并能一键导出PDF或HTML等格式

3. **Markdown PDF**![2-20.png](images_class2/2-20.png)是VS Code的导出插件: 它能将Markdown文件直接转换为**PDF**, HTML, PNG或JPEG等格式, 并支持自定义样式与分页设置

4. **markdownlint**![2-21.png](images_class2/2-21.png)是VS Code的**语法检查**插件: 它实时检测并自动修复Markdown排版问题, 如标题层级, 列表缩进与多余空格, 帮你保持文档格式规范

5. **Markdown Emoji**![2-22.png](images_class2/2-22.png)是VS Code的**表情**插件: 它让Markdown预览支持:emoji:短代码, 把文字符号渲染成表情图标, 让笔记更生动


### 3. 图片处理工具

点击同级目录下的名为 **取色填充工具.html**(本人原创) 的文件即可打开网页

>一个纯本地、单文件的图片编辑小工具——打开一张图片, 把**相连的同色区域**(现在更新了隔山打牛模式, 不相连的相同颜色也可以同时选中)一键换成目标颜色或变成透明, 再用画笔补涂零散像素, 最后导出 PNG 或 `256×256` 的 `.ico` 图标. 
>**不用装软件、不上传服务器**：就一个 `.html`, 双击用浏览器打开就能用, 所有处理都在本机浏览器的`<canvas>`上完成, 图片不会离开你的电脑. 
>**典型用途**：抠掉图片里的纯色背景/水印底色并使其透明, 改掉某个色块的颜色, 以及把一张图快速做成网站/文件夹用的 favicon 图标

下面为将背景图抠成透明的案例: ![2-23.png](images_class2/2-23.png)

### 4. Git

Git 就像一个帮你看管代码的时间机器, 每次改完代码都可以提交一个快照, 以后想回到哪个版本都行; 多人协作时, 大家各自在自己的分支上改, 最后再合并到一起, 不会互相覆盖; 它还能记录谁在什么时候改了什么, 出了问题方便追溯; 简单说, 学会 Git 你就能放心大胆地改代码, 因为总有后悔药可吃, 相当于你在各个时空来回穿梭, 无忧无虑

#### (1) Git和GitHub的区别

先把这两个名字分清楚:

- **Git** 是安装在你电脑上的版本管理工具. 它负责记录文件的变化, 创建版本快照, 切换分支以及合并改动. 即使没有网络, Git也能在本地正常工作
- **GitHub** 是一个网站, 可以把Git仓库放到网上保存, 也方便多人一起协作. 你可以把它理解成存放Git项目的云端空间

所以, Git和GitHub不是同一个东西. 你可以只用Git管理自己电脑上的项目, 也可以把本地Git仓库连接到GitHub, 让代码有一个远程副本


#### (2) 常见词

几个常见词先混个脸熟:

- **仓库 (repository, repo)**: 由Git管理的一整个项目, 包括项目文件和Git保存的历史记录
- **本地仓库**: 存在自己电脑上的仓库
- **远程仓库**: 存在GitHub等网站上的仓库
- **提交 (commit)**: 给当前项目保存一个有说明的版本快照
- **分支 (branch)**: 从一条开发线分出来的另一条开发线, 可以在上面尝试或开发功能, 做完后再合并


#### (3) 配置Git环境

1. 安装**git**: 链接(以WIndows系统x64为例) https://mirrors.tuna.tsinghua.edu.cn/github-release/git-for-windows/git/ ![2-24.png](images_class2/2-24.png)![2-25.png](images_class2/2-25.png)下载完后一路点击下一步即可

2. 以管理员身份打开cmd (ctrl shift enter进入管理员模式), 输入下面这三条命令, 如果显示对应版本则说明安装成功![2-26.png](images_class2/2-26.png)


#### (4) 打开git命令行窗口

这里以VS Code的页面为例

在VSCode中按快捷键`Ctrl ~`打开终端(可能和PixPin存在快捷键冲突), 或者直接右键目标文件(夹), 点击 "在集成终端中打开"
![2-27.png](images_class2/2-27.png)

在终端的Git Bash操作:![2-28.png](images_class2/2-28.png)


#### (5)git一些基本语法和指令(纯手绘版)

关于git的语法这里讲得**有点苛刻**, 可以去b站找相应视频学习或者问AI

1. 查看git版本
	```bash
	git -v
	```
2. 配置用户信息----应用在每次提交代码版本时表明自己身份
	- 配置昵称
		```bash
		git config --global user.name "昵称"
		```
	- 配置邮箱
		```bash
		git config --global user.email "邮箱"
		```
	- 记住用户名和密码
		```bash
		git config --global credential.helper store
		```
	示例: ![2-29.png](images_class2/2-29.png)
	<font color = 'cyan'>补充说明: </font>
	- --global: 全局配置, 对所有仓库生效
	- --system: 系统配置, 对所有用户生效
	- 省略: 本地配置, 只对本地仓库有效
3. 查看git所有配置项
	```bash
	git config --list
	```
	![2-30.png](images_class2/2-30.png)
4. 只列出全局级的配置: 
	```bash
	git config --global --list
	```
	![2-31.png](images_class2/2-31.png)
5. 创建文件并输入内容
	```bash
	echo 内容 > 文件名
	```
6. 打印文件里的内容
	```bash
	cat 文件名
	```
7. 初始化git仓库----要先转换到对应文件夹
	```bash
	git init
	```
	![2-32.png](images_class2/2-32.png)
8. 将工作区的内容添加到暂存区
	```bash
	# 暂存某个文件
	git add 文件名
	# 使用通配符
	git add *.txt
	# 使用目录
	git add .
	```
9. 将暂存区的内容提交到本地仓库
	```bash
	git commit -m "版本说明"
	```
10. 查看仓库提交记录
	```bash
	# 查看详细提交记录
	git log
	# 查看详细提交记录
	git log --online
	```
11. 回退版本----git reset三种模式
	```bash
	# 软回退(保留工作区和暂存区)
	git reset --soft 哈希
	# 硬回退(工作区和暂存区都不保留)
	git reset --hard 哈希
	# 混合回退(默认: --mixed可省, 只保留工作区, 不保留暂存区)
	git reset --mixed 哈希
	# 
	# 回退到上一个版本, 用HEAD^
	git reset --soft HEAD^
	```
	![2-33.png](images_class2/2-33.png)
12. 三种回退方法解释: ![2-34.png](images_class2/2-34.png)![2-35.png](images_class2/2-35.png)![2-36.png](images_class2/2-36.png)
13. 查看本地HEAD移动记录:
	```bash
	git reflog
	```
	和 git log 的区别: 
	- git log: 只显示当前分支可见的提交, 一旦 reset 删掉旧提交, log 里就看不到了
	- git reflog: 不管你怎么回退、切换, 所有曾经访问过的commit都会保存, 保留 30 天左右
14. git的四种状态![2-37.png](images_class2/2-37.png)
15. 查看git状态
	```bash
	git status
	# 简洁版
	git status -s
	```
16. 多种比较
	```bash
	# 比较工作区与暂存区
	git diff
	# 比较工作区与本地仓库HEAD
	git diff HEAD
	# 比较暂存区与本地仓库HEAD
	git diff --cached
	# 或者
	git diff --staged
	# 比较两个版本之间的差异(推荐书写: 旧版本在前, 新版本在后)
	git diff 哈希1 哈希2
	# 比较当前版本和上一个版本的差异
	git diff HEAD~ HEAD
	# 或者
	git diff HEAD^ HEAD
	```
17. 删除文件
	```bash
	# 先从工作区删除文件, 再从暂存区同时删除文件
	rm 文件名
	git add add 文件名
	# 同时删除工作区和暂存区的文件
	git rm 文件名
	# 删除暂存区的文件, 保留工作区的
	git rm --cached 文件名
	```
18. 查看当前目录下暂存的所有文件:
	```bash
	git ls-files
	```
19. git文件状态
	- 未跟踪(U): 从未被git管理过
	- 新添加(A): 第一次被git暂存
	- 未修改(‘’): 三个区域统一
	- 已修改(M): 工作区内容变化
20. 查看文件状态:
	```bash
	git status -s
	```
	第一列表示暂存区的状态, 第二列表示工作区的状态![2-38.png](images_class2/2-38.png)
21. 将暂存区的内容覆盖到工作区
	```bash
	git restore 目标文件
	```
	补充说明: 如果想作用于所有文件则将目标文件改成一个.
22. .gitignore忽略文件----只作用于未被跟踪的文件. 
	- .gitignore 是一个配置文件, 用来告诉git: 哪些文件或文件夹不要跟踪或提交
	- .gitignore 文件放在项目根目录下(也就是和 .git 文件夹同级)
	- .gitignore 文件里的书写规则(每个独占一行)
	```bash
	# 注释行（以 # 开头）
	# 1. 忽略特定文件
	secret.txt
	.env
	# 2. 忽略所有 .log 文件
	*.log
	# 3. 忽略整个文件夹
	node_modules/
	dist/
	build/
	__pycache__/
	# 4. 忽略特定目录下的文件
	logs/*.log
	temp/*.tmp
	# 5. 取反（不忽略某个文件，即使前面匹配了）
	*.log
	!important.log   # 不忽略 important.log
	# 6. 忽略根目录下的文件，但不忽略子目录下的同名文件
	/config.json
	!/subdir/config.json
	```
23. git分支----可变指针HEAD默认指向分支master, HEAD指针会影响工作区/暂存区的代码状态![2-39.png](images_class2/2-39.png)分支的适用场景: ![2-40.png](images_class2/2-40.png)
24. git分支的创建, 切换与查看: 
	- 创建分支命令: 
		```bash
		git branch 分支名
		```
	- 切换分支命令:
		```bash
		git checkout 分支名
		```
	- 查看分支命令:
		```bash
		git branch
		```
	- 创建并立即切换分支:
		```bash
		git checkout -b 分支名
		```
		补充说明: 创建分支是从当前HEAD指针指向的分支基础上面创建的, 如要在其他分支基础上创建分支, 需要切换到相应的分支
25. git分支的快进合并与删除----步骤: 
	1. 先切换回要合入的分支上
	2. 再合并其他分支过来
	合并分支命令:
	```bash
	git merge 其他分支
	```
	删除合并后的分支指针
	删除分支命令:
	```bash
	git branch -d 其他分支
	```
	![2-41.png](images_class2/2-41.png)![2-42.png](images_class2/2-42.png)
26. git分支的非快进合并----当原分支产生新的提交记录后, 再合并原分支对应的其他分支时, 会自动使用多个快照记录合并后产生一次新的提交. 步骤: 
	- 先切换回要合入的分支上
	- 再合并其他分支过来
	- 删除合并后的分支(步骤和命令同上)
	![2-43.png](images_class2/2-43.png)补充说明: 提交记录的顺序按照产生的先后顺序排列, 而非合并的先后顺序
27. git合并冲突----不同分支中, 对同一文件的同一部分修改, git无法干净的合并, 产生合并冲突. 解决:
	- 在vscode中找到冲突文件并手动解决
	- 解决后需要提交一次版本记录
	- 最后删除合并后的分支
	![2-44.png](images_class2/2-44.png)
28. GitHub高级搜索语法指南: ![2-45.png](images_class2/2-45.png)

#### (6)git一些基本语法和指令(纯享版)

##### 1. 第一次使用Git前, 设置提交者信息

Git每次保存提交时, 都会在记录里写上提交者姓名和邮箱. 第一次使用时, 先在终端运行下面两条命令, 把内容换成你自己的名字和邮箱:

```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
```

例如:

```bash
git config --global user.name "Zhang San"
git config --global user.email "zhangsan@example.com"
```

这里填写的邮箱主要是作为提交记录中的身份信息. 它**不等于GitHub密码**, 也不会自动帮你登录GitHub. 如果你不希望公开自己的真实邮箱, 可以在GitHub账户设置里查看GitHub提供的隐私邮箱, 再按它的说明配置.

检查设置是否成功:

```bash
git config --global --list
```

如果输出里能看到 `user.name` 和 `user.email`, 就设置好了. `--global` 表示这台电脑上你的所有Git项目默认使用这组信息. 如果某个项目需要使用另一组身份, 可以在进入该项目后去掉 `--global` 再设置.


##### 2. 创建一个由Git管理的项目

我们先用一个新文件夹练习, 这样不会影响你已有的项目.

1. 在电脑上新建一个文件夹, 例如 `git-practice`.
2. 打开终端, 进入这个文件夹. 比如文件夹在桌面上, 可以在cmd里输入:

```cmd
cd %USERPROFILE%\Desktop\git-practice
```

如果你用PowerShell, 同样可以运行上面的命令. 如果文件夹不在桌面, 就把路径换成你自己的实际路径. 也可以在VS Code里通过“文件 → 打开文件夹”打开它, 再从“终端 → 新建终端”打开已经位于项目目录的终端.

3. 确认终端当前位置是 `git-practice`, 然后输入:

```bash
git init
```

如果看到 `Initialized empty Git repository ...` 之类的信息, 就说明Git已经在这个文件夹里创建了一个本地仓库. Git会在项目中建立一个隐藏的 `.git` 目录, 用来保存版本历史和仓库设置. **不要手动删除或修改 `.git` 目录**, 否则可能会弄丢Git的历史记录.

`git init` 通常只需要在一个项目刚开始交给Git管理时运行一次. 日常写代码不需要反复执行.


##### 3. 看懂Git的三个位置

刚接触Git时, 最容易困惑的是: 我明明改了文件, 为什么Git还要我再执行一个 `add`? 可以把Git管理改动的过程想成整理要寄出的包裹:

1. **工作区 (working tree)**: 你正在编辑的项目文件. 保存文件后, 改动先出现在这里.
2. **暂存区 (staging area)**: 你挑选好、准备放进下一次快照的改动.
3. **本地仓库 (repository)**: 已经提交保存的快照和历史记录.

对应的过程是:

```text
编辑文件  →  git add  →  git commit
工作区       暂存区       本地仓库
```

`git add` 的意思不是“保存到历史里”, 而是“把这次准备提交的内容选出来”. `git commit` 才是真正创建一个新的版本快照.


##### 4. 完成第一次提交

在 `git-practice` 文件夹里新建一个 `hello.txt`, 写入一行文字, 例如:

```text
这是我用Git管理的第一个文件.
```

保存后, 在终端输入:

```bash
git status
```

`git status` 是最常用的检查命令之一. 它会告诉你当前在哪个分支, 哪些文件有改动, 哪些改动已经放进暂存区, 哪些还没有提交. 文件名显示为红色或出现在 `Untracked files` 下, 通常表示它是新文件, Git还没有开始追踪它.

把这个文件放进暂存区:

```bash
git add hello.txt
```

再检查一次:

```bash
git status
```

这时它会出现在 `Changes to be committed` 一类的提示下面, 表示它已经进入暂存区, 准备提交.

现在创建第一个快照:

```bash
git commit -m "创建第一个练习文件"
```

`-m` 后面的文字是这次提交的说明. 提交说明尽量写清楚“这次改动做了什么”, 例如 `添加登录页面` 或 `修复计算器除零问题`. 不要总写 `update`、`改了一下` 这种过几天自己都看不懂的内容.

如果终端提示没有配置 `user.name` 或 `user.email`, 回到上一节完成配置后再提交.


##### 5. 日常保存版本的完整流程

第一次提交之后, 修改 `hello.txt`, 比如在文件末尾加上一行:

```text
我已经学会查看Git状态了.
```

然后在终端依次运行:

```bash
git status
git diff
git add hello.txt
git status
git commit -m "补充Git练习说明"
```

这些命令分别在做什么:

1. `git status`: 看看有哪些文件发生变化.
2. `git diff`: 查看还没有放进暂存区的具体改动. 通常以 `-` 开头的是被删掉的旧内容, 以 `+` 开头的是新增内容.
3. `git add hello.txt`: 选择这次要保存的文件.
4. 再运行一次 `git status`: 确认准备提交的文件没有选错.
5. `git commit -m "..."`: 保存快照并写下说明.

如果这次改了很多文件, 并且确认**当前目录下所有改动都应该一起提交**, 可以使用:

```bash
git add .
```

这里的点 `.` 表示当前目录及其子目录. 刚开始练习时, 建议优先用 `git add 文件名` 指定文件, 这样不容易把临时文件、密码文件或无关改动一起提交.


##### 6. 查看历史记录和文件差异

查看提交历史:

```bash
git log --oneline
```

每一行通常包含一个短提交编号和提交说明. 这就像时间机器上的时间点列表. 要退出较长的历史页面, 可以按 `q`.

查看当前还没有暂存的改动:

```bash
git diff
```

查看已经暂存、下一次准备提交的改动:

```bash
git diff --staged
```

写代码时养成“先看 `git status`, 再看 `git diff`, 确认后再提交”的习惯, 能减少很多误操作.


##### 7. 撤销改动时, 先分清改动在哪个位置

Git里有几种不同的“撤销”, 要先看清楚改动是否已经暂存、是否已经提交.

**情况一: 文件改了, 但还没有执行 `git add`**

如果你确定要丢掉某个文件从上次提交以后产生的所有未暂存改动, 可以运行:

```bash
git restore hello.txt
```

这会把文件恢复到最近一次提交的样子, 该文件未提交的改动会消失. **这个操作通常不能靠Git找回来**, 所以不确定时先不要运行, 可以先复制一份文件或询问老师.

**情况二: 已经执行 `git add`, 但还没有提交**

想把文件从暂存区拿出来, 但保留文件里的修改:

```bash
git restore --staged hello.txt
```

这只会取消“准备提交”的选择, 文件内容仍然保留在工作区.

**情况三: 已经提交, 但发现提交内容有问题**

如果提交还没有分享给其他人, 新手最容易理解的办法是修好文件后再创建一个新提交. 如果这条错误提交已经推送给别人使用, 不要随意删除或改写公共历史, 可以先向老师或组员说明, 再学习用 `git revert` 创建一个反向提交来撤销它.

记住这个区别: `restore` 常用于处理尚未提交的文件改动, `revert` 常用于用一条新提交撤销已经提交的内容. **撤销之前先运行 `git status` 看状态**.



##### 8. 分支是什么

假设主线上的程序已经能正常运行, 你现在想尝试添加一个新功能. 如果直接在主线上修改, 做到一半时别人可能拿到一个不完整的版本. 分支就像从当前版本分出一条独立的开发线, 你可以在这条线上修改和提交, 主线仍然保留原来的状态.

分支能让不同工作并行进行, 但它不会自动替你判断两段代码哪个正确. 合并时如果两个人改了同一处, Git可能需要你手动处理冲突.


##### 9. 创建并切换分支

在练习仓库中, 输入:

```bash
git branch
```

这会列出本地分支. 带 `*` 的是当前所在分支. 刚创建的仓库里, 默认分支通常叫 `main`, 也可能因为Git版本或配置不同而叫别的名字.

创建一条名为 `add-intro` 的新分支:

```bash
git branch add-intro
```

切换到这条分支:

```bash
git switch add-intro
```

也可以用一条命令同时创建并切换:

```bash
git switch -c add-intro
```

部分旧版本Git没有 `git switch` 命令, 可以使用较早的写法:

```bash
git checkout -b add-intro
```

确认当前分支:

```bash
git branch
```

在 `add-intro` 分支上修改 `hello.txt`, 再按日常流程执行 `git add` 和 `git commit`. 这个提交会记录在当前分支上.


##### 10. 切回主分支并合并

完成分支上的修改后, 先查看状态:

```bash
git status
```

如果还有未提交的工作, 先提交或妥善保存, 再切换分支. 然后切回主分支:

```bash
git switch main
```

如果你的主分支叫 `master` 或其他名字, 就把 `main` 换成实际名称. 将 `add-intro` 的内容合并进当前所在的主分支:

```bash
git merge add-intro
```

合并后可以再次检查文件和历史:

```bash
git status
git log --oneline --graph --all
```

等确认合并成功, 并且不再需要这条本地练习分支时, 可以删除它:

```bash
git branch -d add-intro
```

如果Git说这条分支还没有合并, 它会阻止你误删可能还需要的提交. 这时先检查分支, 不要为了消除提示直接换成强制删除命令.


##### 11. 遇到合并冲突怎么办

如果两个分支都修改了同一个文件的同一段内容, Git可能无法判断最终应该保留哪一版, 这时就会产生**合并冲突**. 冲突不是仓库坏了, 而是Git在请你做选择.

冲突文件里可能会出现这样的标记:

```text
<<<<<<< HEAD
当前所在分支的内容
=======
正在合并进来的分支的内容
>>>>>>> add-intro
```

处理流程:

1. 打开冲突文件, 阅读标记上下两边的内容, 和队友确认最终想要的结果.
2. 手动编辑成最终版本, 可以保留其中一边, 也可以把两边的有效内容组合起来.
3. 删除 `<<<<<<<`, `=======`, `>>>>>>>` 这些冲突标记, 并检查文件是否仍然能正常运行.
4. 告诉Git冲突已经处理好, 然后提交:

```bash
git add 冲突文件名
git commit -m "解决合并冲突"
```

如果是在合并过程中发现自己不知道该怎么处理, 可以先输入:

```bash
git status
```

根据提示确认当前操作. 不要直接删除 `.git` 文件夹, 也不要盲目复制覆盖队友的文件.



##### 12. 在GitHub上创建远程仓库

登录GitHub后, 点击右上角的 `+`, 选择 **New repository**. 填写仓库名称, 例如 `git-practice`, 再选择公开或私有.

- **Public (公开)**: 任何人都可以浏览仓库内容. 不要把密码、API key、个人隐私或不应公开的课程资料放进去.
- **Private (私有)**: 通常只有你和你授权的人可以访问. 这也不代表可以随便存放账号密码, 仍要保护敏感信息.

创建仓库时, 如果本地已经有项目和提交, 练习阶段建议暂时不要勾选自动添加 README、`.gitignore` 或许可证. 这样本地和远程仓库就从同一份历史开始, 第一次连接更直观. 建好后, GitHub会显示仓库的网址.


##### 13. 将本地仓库推送到GitHub

在本地项目目录的终端中, 先查看当前分支名称:

```bash
git branch
```

如果希望把当前分支命名为 `main`, 可以运行:

```bash
git branch -M main
```

把下面的地址换成GitHub页面提供的仓库地址:

```bash
git remote add origin https://github.com/你的用户名/git-practice.git
```

这里 `origin` 只是这个远程仓库的常用简称. 检查远程地址:

```bash
git remote -v
```

第一次把 `main` 分支上传到GitHub:

```bash
git push -u origin main
```

第一次推送时, 浏览器可能会打开GitHub登录或授权页面. 按照页面提示完成授权即可. GitHub一般不接受把账户登录密码直接当作Git密码使用, 所以不要把账号密码发给同学, 也不要把访问令牌写进代码或提交到仓库.

推送完成后刷新GitHub仓库网页, 就能看到上传的文件和提交历史了.

几个常用命令的意思:

- `git remote add origin 地址`: 给本地仓库登记一个远程仓库.
- `git push`: 把本地提交发送到远程仓库.
- `-u origin main`: 建立本地 `main` 和远程 `origin/main` 的默认对应关系. 第一次设置后, 后续通常直接运行 `git push` 就可以.

如果GitHub页面上已经有README等文件, 而本地仓库也已经独立提交过, 第一次推送可能会提示两边历史不同. 这时不要直接使用强制推送 `git push --force`. 先停下来查看提示, 通常需要先把远程内容取下来并合并, 或者重新创建一个空的远程仓库.


##### 14. 克隆一个已有项目

如果项目已经在GitHub上, 想把它下载到自己的电脑, 在GitHub仓库页面点击 **Code**, 复制HTTPS地址, 再在你希望存放项目的目录里运行:

```bash
git clone https://github.com/用户名/仓库名.git
```

Git会创建一个项目文件夹, 下载文件和版本历史, 并自动设置远程仓库. 进入新文件夹:

```bash
cd 仓库名
```

之后就可以查看状态、阅读代码、创建分支和进行提交. `clone` 通常是获取一份远程项目完整副本的起点.


##### 15. 把远程的新提交同步到本地

项目多人协作时, 别人可能已经把新提交推送到GitHub. 在自己开始新一轮工作前, 先进入项目目录并运行:

```bash
git pull
```

`git pull` 会从默认远程分支获取新提交, 并尝试整合到当前分支. 如果出现冲突, 按前面的冲突处理流程解决.

日常协作时可以记住:

- 开始工作前先 `git pull`, 尽量拿到队友最新提交.
- 自己完成一小段功能后, 先检查 `git status` 和 `git diff`.
- 确认改动合适后, `git add` 再 `git commit`.
- 需要把本地提交分享给大家时, 运行 `git push`.


##### 16. 多人协作的一般流程

一个适合初学者的协作流程如下:

1. 项目负责人在GitHub创建仓库, 并邀请组员加入.
2. 每位组员用 `git clone 仓库地址` 下载项目.
3. 开始工作前运行 `git pull`, 更新本地项目.
4. 每个人为自己的任务创建分支, 例如 `feature-login` 或 `fix-menu`:

```bash
git switch -c feature-login
```

5. 在自己的分支上修改代码, 期间可以多次 `git add` 和 `git commit` 保存阶段性成果.
6. 把自己的分支推送到GitHub:

```bash
git push -u origin feature-login
```

7. 在GitHub上创建 **Pull Request (PR)**, 请队友检查改动并讨论. PR不是“把代码拉到本地”的命令, 而是一个请求大家查看并将某个分支合并进目标分支的协作页面.
8. 检查和讨论完成后, 由有权限的人在GitHub上合并PR.
9. 回到本地的主分支并更新:

```bash
git switch main
git pull
```

10. 不再需要的功能分支可以在确认合并后删除.

小组作业时, 分支名称最好能看出任务内容, 提交说明也要清楚. 如果多人同时修改同一个文件, 合并时更容易出现冲突, 所以可以提前分工, 或在开工前先和队友沟通哪些文件由谁负责.


##### 17. `.gitignore`: 不要把不该提交的文件放进去

项目里有些文件是电脑或编辑器自动生成的, 有些文件包含本地配置或密码, 通常不需要提交到Git. 我们可以在项目根目录创建一个名为 `.gitignore` 的文本文件, 在里面写上要忽略的文件或文件夹名称.

例如:

```gitignore
# Python缓存
__pycache__/
*.py[cod]

# VS Code本地设置
.vscode/

# 本地环境变量文件, 可能包含密钥
.env

# Windows缩略图缓存
Thumbs.db
```

每行写一个规则, `#` 开头的是注释. 如果你的项目用Java、Node.js或其他语言, 可以请老师或AI根据项目生成合适的 `.gitignore`.

特别注意, `.gitignore` 主要用来阻止**尚未被Git追踪**的文件进入版本管理. 如果某个敏感文件已经被提交过, 之后再把它写进 `.gitignore` 并不会自动从历史记录中删除它. 如果误提交了密码或API key, 应立即撤销或更换这个密钥, 并向项目负责人说明, 不能只依赖删除文件.


#### (7) 常见问题

##### 1. `git status` 显示 `Untracked files` 是什么意思?

表示Git发现了一个新文件, 但它还没有被纳入版本管理. 确认这个文件应该提交后, 用 `git add 文件名` 添加它. 像缓存、编译产物或包含密码的文件, 不一定应该提交.

##### 2. 执行 `git commit` 时说 nothing to commit

通常表示当前没有新的已暂存改动可以提交. 先运行:

```bash
git status
```

如果改动还在工作区, 对应文件还需要 `git add`; 如果已经提交过且没有新修改, 就说明现在没有内容需要保存.

##### 3. 为什么GitHub网页上看不到我刚改的代码?

`git commit` 只是在本地保存快照, 不会自动上传. 还需要成功运行 `git push`, 再刷新GitHub网页.

##### 4. 为什么我推送时提示 `rejected`?

常见情况是远程仓库已经有你本地没有的新提交, 或者本地与远程分支历史不同. 先运行 `git status` 查看状态, 再按照提示考虑 `git pull`. 不要为了让命令“通过”就直接使用 `--force`, 它可能覆盖远程分支上的提交.

##### 5. 为什么删掉文件后, GitHub上还是能看到它?

GitHub展示的是已经推送的提交历史. 在本地删除文件后, 需要把删除操作提交并推送, 最新版本里才会没有它. 旧提交里仍可能保留以前的内容, 所以敏感信息误提交后必须撤销或更换密钥.

##### 6. 终端里输入命令后不知道怎么退出

如果Git打开了较长的历史记录页面, 按 `q` 通常可以退出. 如果命令正在运行并且你确定要中断, 可以按 `Ctrl + C`. 不确定当前发生了什么时, 先阅读终端提示, 不要连续乱按.


#### (8) 一张命令速查表

| 命令                   | 通俗解释          |
| -------------------- | ------------- |
| `git --version`      | 检查Git是否能运行    |
| `git init`           | 在当前文件夹创建本地仓库  |
| `git status`         | 查看当前改动和仓库状态   |
| `git diff`           | 查看尚未暂存的具体改动   |
| `git add 文件名`        | 选择要放进下一次提交的改动 |
| `git commit -m "说明"` | 保存一次本地版本快照    |
| `git log --oneline`  | 查看简洁的提交历史     |
| `git switch 分支名`     | 切换到已有分支       |
| `git switch -c 分支名`  | 创建并切换到新分支     |
| `git merge 分支名`      | 把指定分支合并到当前分支  |
| `git clone 仓库地址`     | 下载远程仓库到本地     |
| `git pull`           | 获取并整合远程的新提交   |
| `git push`           | 把本地提交发送到远程仓库  |

最重要的日常组合还是:

```bash
git status
git diff
git add 文件名
git commit -m "清楚的提交说明"
git push
```

其中 `git push` 只有在本地仓库已经连接到远程仓库, 并且需要分享提交时才使用.



#### (9) 部分词语扫盲

[^1]: **Git**: 一种分布式版本控制系统. 它可以在本地记录项目文件的变化, 创建提交历史, 并通过分支支持并行开发.

[^2]: **版本控制 (version control)**: 记录文件随时间发生的变化, 让我们可以查看历史、比较差异, 并在需要时恢复到过去的状态.

[^3]: **仓库 (repository)**: Git管理项目文件和提交历史的地方. 仓库既可以在本地电脑上, 也可以托管在GitHub等网站上.

[^4]: **工作区 (working tree)**: 当前电脑上实际看到和编辑的项目文件.

[^5]: **暂存区 (staging area)**: 暂时放置本次准备提交内容的区域. 可以从很多文件里挑选一部分提交.

[^6]: **提交 (commit)**: 在Git历史中保存的一次项目状态记录. 一次提交通常包含改动内容、提交者、时间和说明.

[^7]: **分支 (branch)**: 指向一条开发历史的名称. 创建分支后, 可以在独立的开发线上提交改动, 再按需要合并.

[^8]: **合并 (merge)**: 把一条分支上的提交整合到当前分支的过程. 如果改动互相冲突, 需要人来确定最终内容.

[^9]: **远程仓库 (remote repository)**: 托管在另一台电脑或网站上的仓库副本, 常见平台包括GitHub、Gitee和GitCode.

[^10]: **推送 (push)**: 把本地提交发送到远程仓库.

[^11]: **拉取 (pull)**: 从远程仓库获取提交并尝试整合到当前本地分支.

[^12]: **克隆 (clone)**: 从远程仓库复制项目文件和版本历史, 并在本地创建一份仓库.

[^13]: **合并冲突 (merge conflict)**: Git发现不同分支修改了同一处内容, 无法自动决定最终版本时产生的待处理状态.

[^14]: **Pull Request (PR)**: GitHub等平台上的协作请求, 用来请他人检查某个分支的改动, 并讨论是否将其合并到目标分支.










### 5. 租服务器

阿里云网址: https://university.aliyun.com/course/promotion21-activity?clubTaskBiz=subTask..12371010..10262..&userCode=wlsc5cwb

点击立即申请![2-46.png](images_class2/2-46.png)

如果没有学生认证的话需要扫码认证一下
![2-47.png](images_class2/2-47.png)

因为本人学生认证尚未通过(憋笑), 不能继续接着往下的教程, 所以且看B站大学up主教的: [2026年最新白嫖阿里云一年免费服务器大学生专属云工开物活动领取300无门槛抵扣金购买过程详细解说领取方法_哔哩哔哩_bilibili](https://www.bilibili.com/video/BV1aEfZBaEWu/?spm_id_from=333.337.search-card.all.click&vd_source=78420049f8ac2062e6d82c8191154827)











