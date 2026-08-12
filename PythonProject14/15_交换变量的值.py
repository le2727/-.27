#a=10,b=20,将他们的变量数字进行交换

a = 10
b = 20

c = 0   #随便一个变量,临时存储a或b的数据
c = a
a = b
b = c
print(a)
print(b)

a,b = 1,2
a,b = b,a
print(a)
print(b)