"""
直角三角形
"""

# 1. 接收输入，用map转换成三个整数
a, b, c = map(int, input().split())

# 2. 把它们放进一个列表里，并从小到大排序
sides = [a, b, c]
sides.sort()    # 排序后，sides[0]和sides[1]是短边，sides[2]是最长边

# 3. 套用勾股定理进行判断
# 注意:Python里计算平方可以用 ** 2
if sides[0]**2 + sides[1]**2 == sides[2]**2:
    print("YES")
else:
    print("NO")