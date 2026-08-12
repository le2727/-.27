#定义类，创建对象，验证成果
#需求：洗衣机  功能：能洗衣服

class Washer():
    def wash(self):
        print("能洗衣服")  #定义完了类然后创建对象

haier = Washer()   #创建对象

#验收成果
#（1）打印haier对象    #打印地址，说明创建成功
print(haier)
#（2）使用wash功能 --- 实例方法/对象方法 ---对象名.wash()
# 如果抛开class不谈，def就是一个函数，函数就是wash()直接调用，但不能抛开。
# 当一个函数定义在类里面叫做实例方法/对象方法   用法：对象名.函数方法名()

haier.wash()   #wash叫做实例方法