class A(object):       #定义父类，默认object
    def __init__(self):   #添加属性  __init__()
        self.num = 1

    def print_info(self):  #添加方法  def...
        print(self.num)

class B(A):   #定义子类，B继承A类的属性
    pass

#创建对象
result = B()  #B创建result

#操控调用对象，验证结论
result.print_info()  #说明B继承到了A中的属性输出得到1
