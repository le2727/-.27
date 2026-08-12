list1 = [1,2,3,4,5,6]
tuple1 = (10,20,30,40,50,60)
set1 = {100,200,300,400,500,600}

#1.tuple()转化成元组
print(tuple(list1))
print(tuple(set1))

#2.list()转换为列表
print(list(tuple1))
print(list(set1))

#3.set()转换为集合
print(set(tuple1))
print(set(list1))