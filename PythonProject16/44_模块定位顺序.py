#1.自己的文件名不能和已有的模块名重复，重复会无法使用
# import random
# num = random.randint(1,10)
# print(num)


#2.使用from 模块名 import 功能的时候，如果功能名重复，调用到的是最后定义或导入的功能
#把def放在导入模块的后面会报错，放在导入模块前面可以正常执行

# from time import sleep
# def sleep():
#     print("我是自定义的sleep")
# sleep(1)
# print("hello world")

#拓展：变量名字和模块名重复，后面的覆盖前面的。变量可以覆盖模块因为数据是通过引用传递
#问题：import 模块名  不需要担心名字重复的问题
import time
print(time)

time = 1
print(time)