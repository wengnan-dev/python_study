"""
饮料换购
"""
n = int(input())
total = n   # 一开始买到的，先算进喝掉总数
gai = n     # 一开始的瓶盖

while gai >= 3:
    huan = gai // 3     # 可以换几瓶
    total = total + huan
    yu = gai % 3        # 换完剩下的瓶盖
    gai = huan + yu     # 新喝的饮料产生新盖子 + 剩下旧盖子

print(total)