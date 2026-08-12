#对不同对象设置不同的初始化属性--传参
#定义类：带参数的init：宽度和高度  实例方法：调用实例属性



#创建对象：创建多个对象且属性值不同  调用实例方法
class Washer():
    def __init__(self,width,height):  #设置了形参
        self.width = width
        self.height = height

    def print_info(self):
        print(f"洗衣机的宽度是{self.width}")  #调用的数上面的self.weight
        print(f"洗衣机的高度是{self.height}")

haier1 = Washer(10,20)   #传入形参，创建对象时自动调用
haier1.print_info()       #调用实例方法

haier2 = Washer(100,200)
haier2.print_info()

