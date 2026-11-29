"""
range应用练习题-有几个偶数
"""
# 定义变量
num = 100
# 计数器，用来存偶数数量，一开始是0
count = 0

for x in range(1, num):
    # 判断是不是偶数：除以2余数等于0
    if x % 2 == 0:
        count += 1

# 输出
print(f"1到{num}（不含{num}本身）范围内，有{count}个偶数。")