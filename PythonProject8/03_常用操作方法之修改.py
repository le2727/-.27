str = "hello world and itcast and itheima and python"

#1.replace():
new_str1 = str.replace("and","he",9)
print(new_str1)   #替换数字超出会替换全部，默认替换全部
#replace有返回值，是返回值被修改而非原数据，print原来的变量名仍然是原来的数据
#根据数据是否被修改分为 可变数据类型 和 不可变数据类型(原数据类型不被修改)

#2.split()：切割
new_str2 = str.split("and",1)  #会丢失切割的字符；数字是切割次数，切割后的部分是次数+1
print(new_str2)

#3.join():合并
i = ["a","b","c"]
new_ = "...".join(i)
print(new_)

#4.capitalize():
new_str2 = str.capitalize()
print(new_str2)      #Hello world and itcast and itheima and python

#5.title():
new_str3 = str.title()
print(new_str3)    #Hello World And Itcast And Itheima And Python















#
#
# str = "hello world and itcast and itheima and python"
# print(str.replace("and","he"))  #不写次数默认替换全部字符串
#
# print(str.split("and"))   #['hello world ', ' itcast ', ' itheima ', ' python']
#
#
# str1 = ['a','b','c']
# print("...".join(str1))    #a...b...c