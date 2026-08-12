'''
字典的循环遍历
1.循环遍历字典所有的key




'''

dict1 = {"name":"Tom","gender":"男","age":20}

# #遍历key：
# for i in dict1.keys():
#     print(i)
#
# #遍历value:
# for i in dict1.values():  #dict.valus()查找所有的值
#     print(i)
#
# #遍历item:
# for i in dict1.items():
#     print(i)
#
# print("---------------------------------")
#将item遍历得到的键值对进行拆包：就是去掉元组了
for key,value in dict1.items():
    print(key)
    print(value)
