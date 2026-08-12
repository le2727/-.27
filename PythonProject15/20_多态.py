#需求：警务人员和警犬尤其工作，警犬分两种：追击敌人和追查毒品，携带不同的警犬执行不同的工作

#-定义父类，提供公共方法    找到事物后进行分类：狗  人
#-定义子类，重写父类方法     狗来分两个不同的子类
#-传递子类对象给调用者，可以看到不同子类执行效果不同

class Dog(object):
    #定义方法-->他们要干什么
    def work(self):
        pass


class ArmyDog(Dog):
    def work(self):
        print("追击敌人")

class DrugDog(Dog):
    def work(self):
        print("追查毒品")

class Person(object):
    def work_with_dog(self,dog):   #给形参，将来进行传入
        dog.work()

ad = ArmyDog()
dd = DrugDog()

xiaohong = Person()

xiaohong.work_with_dog(ad)  #传入的是哪个参数，调用的就是哪个
xiaohong.work_with_dog(dd)

