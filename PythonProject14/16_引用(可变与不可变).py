# 不可变类型:int --->声明变量保存整型数据，把这个数据赋值到另一个变量，id()检测两个变量的id值
a = 1
b = a

print(b)

#a，b两者地址相同
print(id(a))
print(id(b))

a = 2
print(a)
print(b)   #b仍然是1

print(id(a))
print(id(b))

print("*"*50)

#可变数据类型--列表
aa = [11,22,33]
bb = aa

print(id(aa))
print(id(bb))

aa.append(33)
print(aa)
print(bb)

print(id(aa))
print(id(bb))