name_list = ["Tom","Lily","Rose"]

#append():在列表结尾追加数据
name_list.append("red")
print(name_list)   #可变数据类型，不用再取一个变量名放置
name_list.append(["red","blue"])
print(name_list)

#extend():在列表结尾追加数据，如果数据是列表则会逐一添加到列表
name_list.extend("red")
print(name_list)

 #insert():指定位置添加数据
name_list.insert(1,"aaa")
print(name_list)