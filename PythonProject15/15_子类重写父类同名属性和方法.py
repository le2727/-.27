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
        print(f"运用{self.kongfu}制作煎饼果子")

xiaohong = Student()

xiaohong.make_cake()
print(xiaohong.kongfu)


#Teacher类默认继承object，Student类继承Teacher
print(Student.__mro__)