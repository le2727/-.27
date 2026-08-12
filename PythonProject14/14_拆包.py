#拆包
#拆包元组
def return_num():
    return 100,200

result = return_num()  #返回是一个元组(100,200)

num1,num2 = return_num()  #拆包,返回不同的相对应的值

print(num1)
print(num2)

#拆包字典
dict1 = {"name":"Tom","age":20}
d1,d2 = dict1  #字典中有两个键值对,所以拆包时用两个变量接收数据
print(d1)
print(dict1[d1])
