dict = {10,20,30,40}

#增加
#add()：增加单一数据到集合(追加多个会报错)，追加在任意位置（集合没有顺序，追加的数据是已有的则什么也不做
dict.add(50)
dict.add(50)
print(dict)

# dict.add([10,20,30])
# print(dict)    #报错

#update():追加序列(追加单一数据报错)
dict.update([10,20,30])   #追加无效
dict.update([100,200])
print(dict)