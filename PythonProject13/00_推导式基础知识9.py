'''
一.推导式（列表，字典，集合）：更有风格更简洁的代码
1.列表推导式（列表生成式）：用一个表达式创建（或控制）一个有规律的列表
    (1)直接实现  [i for i in range()]
    list1 = [i for i in range (10)]   #第一个i是返回值
    (2)带if的列表推导式
    list1 = [ i for i in range(10) if i %2 ==0]
    (3)多个for循环实现列表推导式(其实就是for的循环嵌套--里面的循环写在后面)
    list = [(i,j) for i in range(1,3) for j in range(3)]

2.字典推导式：快速合并列表为字典或提取字典中目标数据
    (1)直接实现  {i:j for..in..}
    dict = {i:i**2 for i in range(1,5)}
    (2)快速合并列表为字典   #两个列表数据个数不同len()按少的个数为基准，按多的会报错
    dict2 = {list1[i]:list2[i] for i in range(len(list1))}  #尽量不写固定值，因为是变化的
    (3)提取字典中目标数据
    com = {type:size for type,size in counts.items() if size >= 200}

3.集合推导式：
    (1)直接创建 {i for i in ...}   #特点：去重
    set = {i**2 for i in list1}










'''