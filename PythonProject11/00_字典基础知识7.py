'''
一.字典:有键值对，数据和顺序没有关系也就不支持下标，查找键key就可以
√1.创建：dict1 = {key1:value1,key2:value2,..}  大括号，多个键值对，键值对之间用逗号隔开
        dict2 = {}
        dict3 = dict()
√2.字典的常见操作：可变类型--直接打印原序列名 (列表，字典）
    √(1)增加/修改：
    字典序列[key] = 值  #存在则修改，不存在则增加

    (2)删除：
    del():删除整个字典或者指定键值对，不存在报错
    clear():清空字典，保留空字典{}

    √(3)查找：2k1get
    key值查找(类似下标):  print(dict1["name"]) #与增加修改相似只是查找直接print，没有就报错
    get():查找某个，带s的那些都查一堆数据
        字典序列.get(key,默认值)  #查找的key不存在则返回第二个参数，省略第二个参数则返回None
        print(dict1.get("names",20))  --没有查询到names，返回20
    keys():查找字典中的所有key，返回可迭代对象(后续可以用for进行遍历)
    values():查找字典中的所有value,返回可迭代对象
    items():查找字典中的所有键值对，返回可迭代对象为元组
       print(dict1.items())
       #dict_items([('name', 'Tom'), ('gender', '男'), ('age', 20)])

3.字典的循环遍历：
    (1)遍历字典的key
    (2)遍历字典的value：
        for i in dict1.values():   --dict.valus()查找所有的值
        print(i)

    (3)遍历字典的元素(键值对)item:给的是元组
    --('name', 'Tom')('gender', '男')
    (4)对得到的键值对进行拆包： 因为item()返回可迭代对象，内部是元组，元组有2个，元组数据1是字典的key，元组2是value
        for key,value in dict1.items():
        print(f"{key}={value}")   #拿键值对一对一对处理才取下一对






'''