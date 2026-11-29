"""
演示if elif else练习题：猜猜心里数字
"""

# 定义一个变量数字
num = 10

# 通过键盘输入获取猜想的数字，通过多次if 和elif的组合进行猜想比较
if int(input("请输入第一次猜想的数字：")) == num:
    print("恭喜你猜对了")
elif int(input("不对，再猜一次：")) == num:
    print("恭喜你第二次猜对了")
elif int(input("不对，再猜最后一次")) == num:
    print("恭喜你最后一次猜对了")
else:
    print("Sorry，全部猜错啦，我想的是：10")
