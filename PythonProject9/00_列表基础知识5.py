'''
一.列表 []:可以一次性存储多个数据,且可以为不同数据类型，尽可能存储相同数据类型
1.格式：[数据1，数据2，数据3...]
2.常用操作：增删改查
    (1)查找：
    下标：
        print(str[0])
    index():返回指定数据所在的位置的下标
        列表序列.index(数据，开始位置下标，结束位置下标)
    count():统计指定数据在当前列表中出现次数
    len():访问列表长度，即数据的个数  #不是从0开始的
         print(len(str))

    (2)判断：返回True或False  (两个都是公共操作)
    in():判断是否在某个列表序列
    not in():判断指定数据不在某个列表序列中

    (3)增加：增加指定数据到列表中
    append():列表结尾追加数据，数据是序列则追加整个序列到列表结尾
        列表序列.append(数据)
        name_list.append("red")   #不用定义一个新变量就修改成功，列表是可变数据类型
        name_list.append(["red","blue"]) #追加整个序列到列表结尾  --> ['Tom', 'Lily', 'Rose', 'red', ['red', 'blue']]

    extend():列表结尾追加数据，数据是序列则将序列数据逐一添加到列表结尾
        列表序列.extend(数据)
        #name_list.extend("red")  -->['Tom', 'Lily', 'Rose', 'r', 'e', 'd']
        #name_list.append(["red","blue"])  -->['Tom', 'Lily', 'Rose', 'red', 'blue']

    insert():指定位置新增数据
        列表序列.insert(位置下标，数据)
        #name_list.insert(1,"aaa")  -->['Tom', 'aaa', 'Lily', 'Rose']

    (4)删除：
    del():可以删除指定列表，指定下标的数据
       del 目标：
       #del name_list   ---> 报错
       #del name_list[0]
    pop():删除指定下标的数据，如果不指定下标默认删除最后一个，返回被删除数据
       name_list.pop(1)
    remove():移除列表中某个数据的第一个匹配项
        name_list.remove("Lily")
        print(name_list)
    clear():清空列表
       name_list.clear()

   (5)修改：
    修改指定下标数据：
        name_list[0] = 'aaa'
    reverse():逆置，将列表里的数据反过来
        list = [1,2,3]
        list.reverse()
    sort():排序
        列表序列.sort(key=None,reverse=False)   #reverse表示排序规则，True是降序，False是升序(默认)
        list.sort(reverse=True)

    (6)复制：
    copy():一般把copy出来的数据放置在一个新变量中
        name_list2 = name_list.copy()

3.列表的循环遍历(while,for):依次按顺序访问序列的每一个数据
    使用while:
        name = ["Tom","Lily","Rose"]
        i = 0
        while i < len(name):  #len就是数据个数
            print(name[i])  #要用下标来访问每一个数据，因为不使用下标打印的是name这个列表，然后将列表循环打印3次
            i+=1

    使用for:
        for i in name :   #i就是序列中的每个数据
        print(i)
    #一般优选for循环遍历数据

4.列表嵌套：列表中包含了其他子列表
  (1)创建：一个大列表中再包含小列表   name = [["小红","小明","小绿"],["Tom","Lily","Rose"],["张三","李四","王五"]]
  (2)数据查询： print(name[0][0]) --> 小红






















'''