#先用父类类名.方法调用  --  改成super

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

        #2.1super()带参数的写法
        # super(School,self).__init__()
        # super(School,self).make_cake()   #自己就调用了？

        #2.2
        super().__init__()
        super().make_cake()

class Student(School):
    def __init__(self):
        self.kongfu = "[自研煎饼果子配方]"

    def male_cake(self):
        self.__init__()
        print(f"运用{self.kongfu}制作煎饼果子")

    # def make_Student_cake(self):
    #     self.__init__(self)
    #     self.make_cake(self)
    #
    # def make_School_cake(self):
    #     self.__init__(self)
    #     self.make_cake(self)

    #方法一：
    #子类调用父类属性和方法--->进行封装  (定义的类名修改这里的父类类名也要修改，麻烦且代码量庞大冗余)
    def make_old_cake(self):
    #     Teacher.__init__(self)
    #     Teacher.make_cake(self)
    #     School.__init__(self)
    #     School.make_cake(self)

    #方法二：super()
        #2.1 super(当前类名，self).要调用的函数()
        # super(Student,self).__init__()
        # super(Student,self).make_cake()

        #2.2 super().函数()
        super().__init__()
        super().make_cake()




xiaohong = Student()

xiaohong.make_old_cake()
# xiaohong.make_old_cake()   #School和Teacher都被调用