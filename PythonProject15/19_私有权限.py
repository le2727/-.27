class Teacher(object):
    def __init__(self):
        self.kongfu = "[古法煎饼果子配方]"

    def make_cake(self):
        print(f"运用{self.kongfu}制作煎饼果子")

class School(Teacher):
    def __init__(self):
        self.kongfu = "[黑马煎饼果子配方]"

    def make_cake(self):
        print(f"运用{self.kongfu}制作煎饼果子")

class Student(School,Teacher):
    def __init__(self):
        self.kongfu = "[自研煎饼果子配方]"
        #定义私有属性
        self.__money = 20000

    def get_money(self):
        return self.__money

    def set_money(self):
        self.__money = 30000


    #定义私有方法
    def __info_print(self):
        print("这是私有方法")


    def make_cake(self):
        self.__init__()
        print(f"运用{self.kongfu}制作煎饼果子")

    def make_teacher_cake(self):
        Teacher.__init__(self)
        Teacher.make_cake(self)

    def make_school_cake(self):
        School.__init__(self)
        School.make_cake(self)

class Tudi(Student):
    pass

dahong = Tudi()

print(dahong.get_money())
dahong.set_money()
print(dahong.get_money())