#需求：密码长度不足则报异常(用户输入密码，如果输入的长度不足3位则报错抛出自定义异常并捕获该异常)
#1.自定义异常类--书写异常：继承exception
class ShortInputError(Exception):
    def __init__(self,length,min_len):  #设置初始化属性
        self.length = length
        self.min_len = min_len

#2.设置抛出异常的描述信息 : __str__(self):

    def __str__(self):
        return f"你输入的密码长度是{self.length},密码长度最少是{self.min_len}"


def main():
        #抛出异常，尝试执行：用户输入密码，如果长度小于3，抛出异常
        try:
            password = input("请输入密码：")
            if len(password) < 3:
                #抛出异常类创建的对象
                raise ShortInputError(len(password),3)  #相当于打印
        # 3.捕获异常
        except ShortInputError as result:
            print(result)
        else:
            print("没有异常，密码输入完成")


main()   #一定记得调用函数