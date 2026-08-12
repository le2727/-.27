class Teacher(object):    #定义父类1
    def __init__(self):
        self.kongfu = "[古法煎饼果子配方]"
    def make_cake(self):
        print(self.kongfu)

class School(object):   #定义父类2
    def __init__(self):
        self.kongfu = "[黑马煎饼果子配方]"
    def make_cake(self):
        print(self.kongfu)

class Student(Teacher,School):   #定义子类
    pass

#创建对象
xiaohong = Student()
xiaohong.make_cake()
#操控对象
print(xiaohong.kongfu)