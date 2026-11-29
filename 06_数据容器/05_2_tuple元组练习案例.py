"""
tuple元组的练习案例-元组的基本操作
"""
# 定义一个元组，内容是：('周杰轮', 11, ['football', 'music'])
# 记录的是一个学生的信息（姓名、年龄、爱好）
t1 = ('周杰轮', 11, ['football', 'music'])

# 请通过元组的功能（方法），对其进行
# 1. 查询其年龄所在的下标位置
index = t1.index(11)
print(f"其年龄所在的下标位置是：{index}")
# 2. 查询学生的姓名
name = t1[0]
print(f"学生的姓名是：{name}")
# 3. 删除学生爱好中的football
del t1[2][0]
print(f"删除后的元组内容是：{t1}")
# 4. 增加爱好：coding到爱好list内
t1[2].append("coding")
print(f"增加后的元组内容是：{t1}")