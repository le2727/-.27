#创建一个0-10的列表

#1.用for实现
list = []
# for i in range(10):
#     list.append(i)
# print(list)

#2.用while实现
# i = 0
# while i< 10:
#     list.append(i)
#     i += 1
# print(list)

#3.用推导式实现
list1 = [i for i in range (10)]   #第一个i是返回值
print(list1)