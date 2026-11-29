"""
list列表练习案例：取出列表内的偶数
"""
# 定义一个列表，内容是：[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# 遍历列表，取出列表内的偶数，并存入一个新的列表对象中

# 使用while循环操作
new_list1 = []
i = 0   # 下标，从0开始
while i < len(nums):
    num = nums[i]
    if num % 2 == 0:    # 判断是不是偶数
        new_list1.append(num)
    i = i + 1
print(f"通过while循环，从列表：{nums}中取出偶数，组成新列表：{new_list1}")

# 使用for循环操作
new_list2 = []
for num in nums:
    if num % 2 == 0:
        new_list2.append(num)
print(f"通过for循环，从列表：{nums}中取出偶数，组成新列表：{new_list2}")