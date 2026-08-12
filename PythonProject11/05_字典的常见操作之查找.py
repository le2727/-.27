dict1 = {"name":"Tom","gender":"男","age":20}

# #1.使用key值查找
# print(dict1["name"])
# # print(dict1["id"])
#
# #2.使用函数进行查找
# #使用get查找
print(dict1.get("name"))
print(dict1.get("names"))
print(dict1.get("name",20))

# #使用keys:查找字典中所有的key，返回可迭代对象(后续可以用for遍历的对象)
# print(dict1.keys())
#
# #使用values：查找字典中的所有value，返回可迭代对象
# print(dict1.values())
#
# #使用items:查找字典里的所有键值对，返回可迭代对象为元组
# print(dict1.items())  #--dict_items([('name', 'Tom'), ('gender', '男'), ('age', 20)])