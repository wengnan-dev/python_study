"""
演示lambda匿名函数
"""

# 定义一个函数,接收其他函数输入
def test_func(computer):
    result = computer(1, 2)
    print(f"结果是:{result}")
# 通过lambda匿名函数的形式,将匿名函数作为参数输入
test_func(lambda x, y: x + y)