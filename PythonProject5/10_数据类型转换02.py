#1.float()--将数据转换成浮点型
num1 = 1
str1 = "10"
print(float(num1))
print(float(str1))
print(type(float(num1)))
print(type(float(str1)))

#2.str()--将数据转换成字符串类型
print(str(num1))
print(str(str1))
print(type(str(num1)))
print(type(str(str1)))

#3.tuple()--将序列转换成元组
list1 = [10,20,30]
set1 = {20,30,40}
print("*********************转换成元组tuple()*****************************")
print(tuple(list1))
print(tuple(set1))     #集合是无序的
print(type(tuple(list1)))       #是组合数据类型之间才可以转换

#4.list()--将数据转换成列表
tuple1 = (10,20,30)
print("***********************list()*****************************")
print(list(tuple1))
print(type(list(tuple1)))

#5.eval()--计算在字符串中的有效python表达式并返回一个对象
str2 = "1"
str3 = "1.1"
str4 = "(1000,2000,3000)"
str5 = "[1000,2000,3000]"
print("********************************")
print(eval(str2))
print(type(eval(str2)))     #引号里面是什么就是什么
print(type(eval(str3)))
print(type(eval(str4)))
print(type(eval(str5)))


#1.float()--将数据转换成浮点型
num1 = 1
str1 = "10"

#2.str()--将数据转换成字符串类型

#3.tuple()--将序列转换成元组
list1 = [10,20,30]

#4.list()--将数据转换成列表
tuple1 = (10,20,30)

#5.eval()--计算在字符串中的有效python表达式并返回一个对象
str2 = "1"
str3 = "1.1"
str4 = "(1000,2000,3000)"
str5 = "[1000,2000,3000]"