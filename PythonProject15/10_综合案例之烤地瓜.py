'''1.了解需求  2.分析步骤   3.代码落地    --->定义类 ，创建对象
需求：定义类：(对事物进行分类) --> 定义地瓜类
    地瓜的属性：__init__()
              被烤的时间
              地瓜的状态
              添加的调料
    地瓜的方法：#两个实例方法
              被烤 --- 用户根据意愿设定每次烤地瓜的时间
                     判断地瓜被烤的总时间是在哪个区间，修改地瓜的状态
             添加调料 --- 用户根据意愿设定添加的调料
                        将用户添加的调料储存
    显示对象的信息  __str__()
'''
class SweetPotato():
    def __init__(self):
        self.cook_time = 0
        self.cook_state = "生"
        self.cook_flavour = []   #将来的调料要存储

    def cook(self,time):   #要有time
        """烤地瓜方法"""
        #1.计算地瓜整体烤过的时间
        self.cook_time += time   #因为可能会过一会看一次所以是之前被烤过的时间加上这一次烤过的时间才是整体时间
        #2.用整体时间来判断地瓜的状态
        if 0 <= self.cook_time < 3:
            self.cook_state = "生的"

        elif 3 <= self.cook_time <5:
            self.cook_state = "半生不熟"

        elif 5 <= self.cook_time < 8:
            self.cook_state = "熟了"

        elif self.cook_time >= 8:
            self.cook_state =  "烤糊了"

    def add_flavour(self,flavour):  #用户意愿的调料追加到调料列表
        self.cook_flavour.append(flavour)   #加列表，肯定使用的那个方法


    def __str__(self):
        return f"这个地瓜烤了{self.cook_time}分钟，状态是{self.cook_state}，调料有{self.cook_flavour}"

#创建对象，测试实例属性和实例方法
digua1 = SweetPotato()     #创建对象
print(digua1)     #初始状态---打印对象时，如果创建对象的类有_str_()魔法方法，则返回的是后面的返回值，否则打印的是对应地址

digua1.cook(2)    #传参到后面的函数里面
digua1.add_flavour("辣椒面")
print(digua1)    #传了参数进去结果不一样了

digua1.cook(2)
digua1.add_flavour("酱油")   #列表是可变类型所以不会被替换
print(digua1)   #时间增加，self.cook_time += time
