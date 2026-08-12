'''
1.按经验将不同的变量存储不同的类型数据

2.验证这些数据到底是什么类型--检验数据类型--type(数据)

'''

print("--------------基本数据类型：----------------")
num1 = 1
num2 = 1.1
print(type(num1))
print(type(num2))

a = "hello world"
b = True #False
print(type(a))
print(type(b))

print("--------------组合数据类型：----------------")
c = [1,2,3]                     #列表list
d = {"name":"Tom","age":19}     #字典dict
e = (1,2,3)                     #元组tuple
f = {1,2,3}                     #集合set

print(type(c))
print(type(d))
print(type(e))
print(type(f))
