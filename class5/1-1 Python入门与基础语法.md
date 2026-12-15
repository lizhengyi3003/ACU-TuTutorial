# 1-1 Python入门与基础语法

前面写过 JavaScript，现在换一种语言做同样的事：接收数据、处理数据、输出结果。Python 可以写脚本和后端程序。本课先在终端运行，暂时不用框架。

## 1. 让第一个文件运行起来

class1 已经介绍过 Python 和 VS Code 环境。打开 `class5` 文件夹，按下 VS Code 的终端快捷键，在 PowerShell 中运行：

```powershell
python --version
python sources/python/basics.py
```

也可以自己新建 `hello.py`，写入下面两行并保存：

```python
name = "ACU"
print(f"你好，{name}！")
```

再执行 `python hello.py`，应该看到 `你好，ACU！`。`.py` 文件保存的是代码；Python 解释器负责执行它。终端里的 `>>>` 表示正在 Python 交互环境中，在这里用 `exit()` 退出后再输入 PowerShell 命令。

## 2. 变量和数据类型

```python
name = "小明"       # str，字符串
age = 18            # int，整数
score = 92.5        # float，浮点数
passed = True       # bool，布尔值，首字母大写
nickname = None     # 暂时没有值
print(type(score))  # <class 'float'>
```

变量名用字母、数字和下划线组成，不能以数字开头，也不能使用 `if`、`for` 等关键字。建议用 `student_name` 这种命名方式。`=` 是赋值，`==` 是判断是否相等。

Python 不要求先写 `let`、`const`，也通常不在行末写分号。变量可以重新赋值，但不要让同一个变量一会儿装分数、一会儿装姓名。

| 运算 | 示例 | 结果 |
| --- | --- | --- |
| 加减乘除 | `7 / 2` | `3.5` |
| 向下取整除法 | `7 // 2` | `3` |
| 取余 | `7 % 2` | `1` |
| 乘方 | `2 ** 3` | `8` |
| 比较 | `score >= 60` | `True` |
| 逻辑运算 | `age >= 18 and passed` | `True` |

`//` 是向负无穷取整，例如 `-7 // 2` 为 `-4`。Python 的逻辑运算符是 `and`、`or`、`not`；判断空值写 `nickname is None`。

## 3. 字符串与输入输出

```python
text = "  我想学习Python  "
print(text.strip())       # 去掉两端空白
print(len(text.strip()))  # 字符数量
print("Python" in text)   # True，是否包含
print(text.strip()[:2])   # 我想，切片不包含结束下标
```

字符串可以用单引号或双引号，但左右必须配对。`f"姓名：{name}"` 是格式化字符串，会把变量值放到对应位置。

```python
name = input("请输入姓名：").strip()
age = int(input("请输入年龄："))
print(f"{name}明年{age + 1}岁")
```

`input()` 得到的一定是字符串，`"18" + "1"` 得到 `"181"`。要做整数计算，先用 `int()` 转换；输入“十八”会出现 `ValueError`，下一节再学习如何处理。

## 4. 条件判断与缩进

```python
score = 82
if score >= 90:
    print("优秀")
elif score >= 60:
    print("通过")
else:
    print("继续练习")
```

Python 通过缩进划分代码块，冒号后面的代码一般缩进4个空格。同一层的缩进要一致，不要混用 Tab 和空格。上面的程序只执行第一个满足条件的分支，输出 `通过`。

**动手改一处。** 把分数分别改为90、60和59，先预测输出，再运行核对边界。

## 5. 循环

```python
for number in range(1, 4):
    print(number)
```

依次输出1、2、3。`range(1, 4)` 包含1、不包含4。`for` 还可以遍历字符串、列表等容器。

```python
attempts = 0
while attempts < 3:
    attempts += 1
    print(f"第{attempts}次练习")
```

`while` 在条件成立时不断执行。写循环时要想清楚条件何时变为假；否则需要按 `Ctrl+C` 中断。`break` 结束整个循环，`continue` 跳过本次剩余代码。

```python
for number in range(1, 6):
    if number == 3:
        continue
    print(number)  # 1、2、4、5
```

## 6. 这一节做个小练习

计算1到100所有偶数的和。提示：先定义 `total = 0`，循环中判断 `number % 2 == 0`，再累加。应得到2550。不要直接复制答案，试着解释为什么 `range()` 的结束值要写101。

下一节：[容器与函数](1-2%20容器与函数.md)。扩展阅读：[Python官方教程](https://docs.python.org/3/tutorial/)。
