#魔法方法值init
#目标：定义魔法方法设置初始化属性，并访问调用
'''
1.定义类
init魔法方法：width和height
添加实例方法：访问实例属性
2.创建对象
3.验证成果
调用实例方法
'''
class Washer():
    def __init__(self):
        #添加实例属性
        self.width = 500
        self.height = 800

    def print_info(self):  #在这个里面调用上面魔法方法中的属性
        print(f"洗衣机的宽度是{self.width}")
        print(f"洗衣机的高度是{self.height}")

haier = Washer()
haier.print_info()
