#快速合并两个列表为一个字典
list1 = ["name","age","gender"]
list2 = ["Tom",20,"man"]


#创建一个字典：字典key是1-5，value是这个数字的2次方


#提取上述电脑数量大于等于200的字典数据
counts = {"MBP":268,"HP":125,"DELL":201,"Lenovo":199,"acer":99}








#1.
# dict2 = {list1[i]:list2[i] for i in range(len(list1))}   #len()函数里面要的就是序列名
# print(dict2)

#2.
# dict1 = {i:i**2 for i in range(1,5)}
# print(list1)

#3.
# com = {type:size for type,size in counts.items() if size >= 200}
# print(com)