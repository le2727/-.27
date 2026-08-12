str1 = "aa"
str2 = "bb"

list1 = [11,22,33]
list2 = [44,55,66]

dict1 = {"name":"Red"}
dict2 = {"age":20}

tuple1 = (11,22)
tuple2 = (33,44)

#公共用法”+“
print(str1+str2)   #字符串
print(list1+list1)  #列表
print(tuple1+tuple1) #元组
# print(dict1+dict2)  #字典，不能使用会报错

#公共用法”*“
print(str1*2)  #重复
print(tuple1*2)
print("-"*100)
# print(dict1*dict2)

#公共用法in和not in
print("aa" in str1)
print("aa" not in str1)

print(10 in list1)
print(10 not in list1)

print(11 in tuple1)

print("*"*100)

print("name" in dict1)
print("name" in dict1.keys())   #查找所有key返回一个可迭代对象
print("age" in dict2)
print(10 in dict2)