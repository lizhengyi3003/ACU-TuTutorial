"""1-1 的示例：变量、类型、判断、循环。

运行方式（在 class5 目录）：
    python sources/python/basics.py
"""

name = "小明"
age = 18
score = 92.5
passed = True
nickname = None

print("== 变量与类型 ==")
print(f"姓名：{name}，年龄：{age}，分数：{score}")
print(f"passed 的类型是 {type(passed).__name__}，nickname 的值是 {nickname}")

print("\n== 运算 ==")
print(f"7 / 2  = {7 / 2}")    # 3.5，真除法
print(f"7 // 2 = {7 // 2}")   # 3，向下取整
print(f"7 % 2  = {7 % 2}")    # 1，余数
print(f"2 ** 3 = {2 ** 3}")   # 8，乘方

print("\n== 条件判断 ==")
if score >= 90:
    print("优秀")
elif score >= 60:
    print("通过")
else:
    print("继续练习")

print("\n== for 循环 ==")
for number in range(1, 4):
    print(number, end=" ")
print()

print("\n== continue 跳过 3 ==")
for number in range(1, 6):
    if number == 3:
        continue
    print(number, end=" ")
print()

print("\n== while 循环 ==")
attempts = 0
while attempts < 3:
    attempts += 1
    print(f"第{attempts}次练习")

print("\n== 1 到 100 的偶数和 ==")
total = 0
for number in range(1, 101):
    if number % 2 == 0:
        total += number
print(f"结果：{total}")
