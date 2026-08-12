class Washer():
    def wash(self):
        print("我会洗衣服")
        print(self)

haier = Washer()   #创建对象
print(haier)

haier.wash()  #haier调用wash函数，将haier传入到self
#打印对象haier和打印self得到的内存地址相同，所以self指的是调用该函数的对象