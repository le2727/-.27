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
        self.kongfu = "[自研煎饼果子配方]"

    def make_cake(self):
        self.__init__()
        print(f"运用{self.kongfu}制作煎饼果子")

    def make_teacher_cake(self):   #子类调用父类同名属性和方法
        Teacher.__init__(self)
        Teacher.make_cake(self)

    def make_school_cake(self):
        School.__init__(self)
        School.make_cake(self)

class Tudi(Student):
    pass



#创建对象
xiaohong = Tudi()   #子类的子类也继承了属性和方法

#操控对象
xiaohong.make_cake()
xiaohong.make_teacher_cake()
xiaohong.make_school_cake()   #用子类的子类调用父类的属性和方法
