class Teacher(object):
    def __init__(self):
        self.kongfu = "[古法煎饼果子配方]"
    def make_cake(self):
        print(f"运用{self.kongfu}制作煎饼果子")

class School(object):
    def __init__(self):
        self.kongfu = "[黑马煎饼果子配方]"
    def make_cake(self):
        print(f"运用{self.kongfu}制作煎饼果子")

class Student(Teacher):
    def __init__(self):
        self.kongfu = "[独家煎饼果子配方]"
    def make_cake(self):
        self.__init__()  #子类自己再调用属性前进行初始化，不初始化调用的就是上一个初始化的
        print(f"运用{self.kongfu}制作煎饼果子")

    #创建新函数，把父类里面的def后面的初始化和函数搬运过来,而且子类自己也要进行初始化  --> 类名.xxx
    def make_Teacher_cake(self):
        Teacher.__init__(self)   #调用父类方法，保证调用到的也是父类属性，在调用方法之前调用父类的初始化
        Teacher.make_cake(self)  #必须都写self，将来能把对象传入到这里。自己的__init__()里面没有写self因为前面有。。

    def make_School_cake(self):
        School.__init__(self)
        School.make_cake(self)


xiaohong = Student()

xiaohong.make_cake()
xiaohong.Student()
xiaohong.make_School_cake()