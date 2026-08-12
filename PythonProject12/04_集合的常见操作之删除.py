dict = {10,20,30,40,50}

#1.使用remove()进行删除指定数据
# dict.remove(10)
# # dict.remove(100)   #不存在报错
# print(dict)
#
# #2.使用discard()删除指定数据
# dict.discard(40)
# dict.discard(400)   #不存在也不报错
# print(dict)

#3.使用pop()随机删除数据，返回被删除的数据
dict1 = dict.pop()
print(dict1)