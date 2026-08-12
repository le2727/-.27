t1 = ("aa","bb","cc","dd")

#1.使用下标进行查找
print(t1[1])

#2.使用index()进行查找，不在报错
t2 = t1.index("aa")
print(t2)       #返回下标

#3.使用count()统计出现次数
t3 = t1.count("bb")  #
t4 = t1.count("aa")  #
print(t3)
print(t4)

#4.使用len()，数据的个数
print(len(t1))