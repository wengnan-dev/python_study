"""
买不到的数目
"""

a, b = map(int, input().split())

# 判断n能不能买到
def can_buy(n):
    for i in range(n // a + 1):     # 假设买 i 包 a 颗的
        for j in range(n // b + 1): # 假设买 j 包 b 颗的
            if i * a + j * b == n:
                return True
    return False

# 从 1000 开始往回找，找到第一个买不到的
ans = 0
for i in range(1000, 0, -1):
    if not can_buy(i):
        ans = i
        break

print(ans)