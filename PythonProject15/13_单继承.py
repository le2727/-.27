class Teacher(object):  #定义父类
    def __init__(self):
        self.kongfu = "[古法煎饼果子]"
    def make_cake(self):
        print(f"运用{self.kongfu}制作煎饼果子")

class Student(Teacher): #定义子类
    pass

#创建对象
xiaohong = Student()

#操控对象
xiaohong.make_cake()
print(xiaohong.kongfu)