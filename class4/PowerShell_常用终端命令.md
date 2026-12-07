# PowerShell 常用终端命令

以下示例适用于 Windows PowerShell。表格用于查阅，文末的练习可以在同一个终端中逐行执行。

## 命令速查

| 命令 | 用途 | 示例 |
| --- | --- | --- |
| `pwd` | 显示当前所在目录的完整路径 | `pwd` |
| `ls` | 列出目录中的文件和文件夹 | `ls` 查看当前目录，`ls .\sources` 查看子目录 `sources` |
| `cd` | 切换目录 | `cd .\sources` 进入 `sources`，`cd ..` 返回上一级 |
| `mkdir` | 新建文件夹 | `mkdir 终端练习` |
| `New-Item` | 新建空文件 | `New-Item -ItemType File -Path .\笔记.txt` |
| `Set-Content` | 写入文本，覆盖文件原有内容 | `Set-Content .\笔记.txt '今天学会了使用终端。' -Encoding utf8` |
| `cat` | 读取文本文件内容 | `cat .\笔记.txt` |
| `cp` | 复制文件 | `cp .\笔记.txt .\副本.txt` |
| `mv` | 移动文件，也可在同一目录中改名 | `mv .\副本.txt .\备份.txt` |
| `rm` | 删除文件，通常不经过回收站 | `rm .\备份.txt` |
| `Get-Help` | 查看命令的帮助 | `Get-Help Copy-Item -Examples` 查看复制文件的示例 |

路径开头的 `.\` 表示当前目录，`..` 表示上一级目录。路径含空格时用引号括起来，例如 `cd '.\练习 文件'`。

