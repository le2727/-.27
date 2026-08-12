# str1 = "aa,bb,cc"
# str2 = "bb"
#
# list1 = [11,22,33]
# list2 = [44,55,66]
#
# dict1 = {"name":"Red","age":20}
# dict2 = {"age":20}
#
# tuple1 = (11,22)
# tuple2 = (33,44)
#
# set1 = {10,20,30,40}
#
#
# #len()  统计数据的个数
# print(len(str1))
# print(len(list1))
# print(len(dict1))
# print(len(tuple1))
# print(len(set1))
#
# #del
# # del (list1)
# # print(list1)
#
# # del str1
# # print(str1)
#
# del dict1["name"]
# print(dict1)
#
#
#
# #max()与min()
# print(max(list1))
# print(min(list1))
# print(max(str1))
# print(max(dict1))
#
# #range(start,end,step) 生成指定范围的数字的可迭代对象，可供for循环进行遍历
# # for i in range(1,10,1):
# #     print(i,end=" ")
#
# # for i2 in range(1,10,2):
# #     print(i2,end=" ")
#
# #enumerate(可遍历对象，start=0)：
# for i in enumerate(str1):
#     print(i)
# print("*"*100)
#
# for a in enumerate(list1):
#     print(a)
# print("*"*100)
#
# for b in enumerate(dict1):
#     print(b)
# print("*"*100)
#
#

list1 = ["name","age","gender"]
list2 = ["Tom",20,"man"]

for i in range(len(list1)):
    print(list1[i])