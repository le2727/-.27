#依次打印列表中的各个数据
'''
1.准备数据
2.循环while
    while 条件(使用len())：
    遍历：依次按顺序访问列表的每一个数据

'''
name = ["Tom","Lily","Rose"]
i = 0
while i < len(name):#len就是数据个数
    print(name[i])
    i+=1