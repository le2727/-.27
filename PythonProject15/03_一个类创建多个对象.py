#1.一个类是否能够创建多个对象   2.多个对象都调用函数时，self地址是否相同

#定义类
#创建对象
#self：调用该函数的对象

class Washer:
    def wash(self):
        print("能洗衣服")
        print(self)

haier = Washer()   #创建对象   可以访问到所有的类与方法
haier2 = Washer()

haier.wash()   #实例方法
haier2.wash()
