'''
#学生管理系统需求：
1.新增一个学生(输入名字，成绩创建对象)
2.




1.定义类  ---> 有几个类，这个类有什么属性(写进__init__,然后是否需要__str__展示),可以做什么(定义函数def)
2.创建对象 ---> 变量名 = 类()
3.操控对象 ---> 方法 -- 对象.方法(参数)
              属性 --  对象.属性

#定义类 ： (1)学生类  --->  属性：__init__():姓名，班级，年龄，分数，学号    __str__():打印展示这条学生信息
                         方法：

        ---此类只是代表一个学生，要做修改管理操作要再加一个类来专门干活，相当于一个文件文件夹装全部卡片，可以子新增，丢弃，翻看，修改

         (2)管理类   --->  属性： ！！拿个东西把后面创建的变量给存储起来  student_list = [ ]
                          方法：增加，查看，查找，删除
'''



class Student():
    def __init__(self,name,grade):
        #自定义几个属性，这些属性变量是变化的，后续传参进去。
        #学生姓名
        self.name = name
        #学生成绩
        self.grade = grade

    def __str__(self):
        return (f"学生姓名:{self.name}，学生的成绩:{self.grade}")

class Manager():  #这里不能继承Student，首先管理员根本不是一种学生，而且管理员不需要学生类的这些属性
    def __init__(self):
        self.student_list = []

    #新增学生:接收一个学生对象添加到列表
    def add_student(self,stu):
        self.student_list.append(stu)  #stu就是一个占位符，后续使用时将实参传入进来

    #查看全部已经录入的学生
    def show_student(self):
        i = 0
        while i < len(self.student_list):
            print(self.student_list[i])
            i += 1

    #根据名字查找某个学生
    def find_by_name(self,name):
        for stu in self.student_list:
            if stu.name == name:
                return stu
        return None

    #修改查找到的学生成绩和名字
    def modify_grade(self,name,new_grade):
        #调用自己的查找方法，拿到学生
        stu = self.find_by_name(name)
        #判断是否可以找到
        if stu is not  None:
            stu.grade = new_grade
            return True   #修改成功，返回标记
        else:
            return False    #找不到，修改失败

    #删除某个学生的记录
    def del_student(self,name):
        #找到学生对象
        stu = self.find_by_name(name)
        if stu is not None:
            self.student_list.remove(stu)
            return True
        else:
            return False

#独立的菜单栏打印
def show_menu():
    print("---------学生管理系统------------")
    print("1.新增学生")
    print("2.查看全部学生")
    print("3.按名字查找学生")
    print("4.修改查找的学生成绩")
    print("5.删除学生")
    print("0.退出系统")

#创建主循环
#(1)创建对象
mgr = Manager()
#(2)While True 无限循环
while True:
    show_menu()
    choice = input("请输入功能序号：")

    if choice == "1":
        #1.新增学生：收集名字，成绩来创建对象，调用add_student
        name = input("请输入学生的姓名：")
        grade = int(input("请输入学生的成绩："))                          #--->用户填写信息
        new_stu = Student(name,grade)   #用这两个数据，生成一个新的学生     #--->打印出一张属于小红的专属身份证(new_stu就是这张身份证的名字)
        mgr.add_student(new_stu)   #交给管理器存进列表                   #--->把这张身份证放进册子(student_list)进行储存
        print("添加成功！")

    elif choice == "2":
        #2.显示所有学生
        print("----------学生列表------------")
        mgr.show_student()

    elif choice == "3":
        #3.获取用户想要查找的名字
        name = input("输入你要查找的学生名字：")
        new_stu2 = mgr.find_by_name(name)   #交给管理员去找，查出来的学生放到new_stu2中
        if new_stu2 is not None:
            print(new_stu2)   #不是空的就说明找到了，打印这个学生
        else:
            print("找不到该学生")

    elif choice == "4":
        #4.修改成绩
        name = input("请输入要修改的学生名字：")
        new_grade = int(input("请输入新成绩："))
        new_stu3 = mgr.modify_grade(name,new_grade)   #调用管理员的修改方法，拿到成功/失败标记
        if new_stu3:      #这里写不写none好像不一样？
            print("修改成功")
        else:
            print("修改失败，找不到该学生")

    elif choice == "5":
        #5.删除学生
        name = input("请输入要删除的学生：")
        new_stu4 = mgr.del_student(name)
        if new_stu4:
            print("删除成功")
        else:
            print("删除失败，找不到该学生")

    elif choice == "0":
        print("退出程序")
        break

    else:
        print("输入错误，请输入0~5之间的数字！")
        print("--"*30)