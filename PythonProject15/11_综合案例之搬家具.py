#需求：将小于房子剩余面积的家具摆放到房子里
'''  这个事物有什么(init)，能干什么(def)
1.定义类：属性(拥有什么 n.) -->  写进init里面(实例属性)
        方法(能做什么 v.) --> 摆放家具(小于房子剩余面积的家具)递增，搬进来面积会变小   def ...(实例方法)

家具：属性-->家具名称，家具占地面积

房子：属性-->房子的地理位置，占地面积，剩余面积，家具列表[]  √
    方法-->容纳家具(家具面积小于房子剩余面积)，满足的添加到列表[]
    使用__str__()显示



2.创建对象：变量名 = 类名()
3.操控对象：调用动作 --> 对象.方法(参数)
          查看信息 --> 对象.属性
                     print(对象)

'''

class Furniture():
    def __init__(self,name,area):  #不能赋值具体数据，后续创建变量时传入所以使用形参
        #家具名字
        self.name = name  #写这个就是要自定义且存储
        #家具占地面积
        self.area = area

class Home():
    def __init__(self,address,area):   #准备两个形参是为了让一个类创建多个对象
        #房子地理位置
        self.address = address
        #房屋面积
        self.area = area
        #房屋剩余面积
        self.free_area = area  #没有搬入家具时，房屋面积与剩余面积相同
        #家具列表
        self.jiaju = []

    def __str__(self):
        return f"房子坐落于{self.address},房屋的面积是{self.area},搬入家具后剩余面积为{self.free_area},家具有{self.jiaju}"

    def add_furniture(self,item):  #家具的两个属性分别传太麻烦直接再定义一个，
        """添加家具"""
        #如果 家具占地面积<=房子剩余面积 ：可以搬入(家具列表添加家具名字并房子剩余面积更新)
        #否则 提示用户家具太大，剩余面积不足无法容纳
        if self.free_area >= item.area:
            self.jiaju.append(item.name)
            #家具搬入后，房屋面积=之前剩余面积-该家具面积
            self.free_area -= item.area
        else:
            print("家具太大，剩余面积不足，无法容纳")


#创建对象
#家具
bed= Furniture("双人床",6)
sofa = Furniture("沙发",10)  #同一个类创建了多个对象
basket = Furniture("篮球场",800)
#房子
house1 = Home("湖南省益阳市",200)
print(house1)

#操控对象
#调用，传参
house1.add_furniture(bed)  #bed是引用，作为实参传入
print(house1)
house1.add_furniture(sofa)
print(house1)
house1.add_furniture(basket)
print(house1)