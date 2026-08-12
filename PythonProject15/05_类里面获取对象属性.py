class Washer():   #定义类
    def wash(self):
        print("洗衣服")

    def print_info(self):
        print(f"haier洗衣机的高度为{self.height}")
        print(f"haier洗衣机的宽度为{self.width}")


haier = Washer()   #创建对象

haier.width = 800   #创建对象后才能添加对象属性
haier.height = 600

#对象调用实例方法
haier.print_info()