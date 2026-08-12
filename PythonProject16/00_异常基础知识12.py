'''
一.异常  -- bug
   1.异常：
    (1)定义：尝试执行某句有异常的代码，万一发生错误，执行另一句没有错误的代码，让程序以不报错推进
    (2)写法：
        try：
            可能发生错误的代码
        except:
            如果出现异常执行的代码

    2.捕获异常
    (1)捕获指定异常：
       写法：
        try:
            可能发生错误的代码
        except 异常类型：
            如果捕获到该异常类型执行的代码
     #如果尝试执行的代码的异常类型和要捕获的异常类型不一致，则无法捕获异常(即不会执行except后面的代码)
     #一般try下方只放一行尝试执行的代码

    (2)捕获多个异常：不能断定异常类型是哪一个
      写法：把要捕获的异常类型的名字放在except后面，并使用元组的方式书写

    (3)捕获异常描述信息
      异常描述信息：查看具体错误信息 --> 控制台报错的文字中红字最下排冒号后面英文
      写法：
      try:
         可能发生错误的代码
      except (NameError,ZeroDivisionError) as result：
          print(result)

    (4)捕获所有异常： Exception--所有程序异常的父类
      作用：不需要去指定具体的异常类型，直接使用Exception捕获所有异常

    (5)异常的else： else--如果没有异常要执行的代码
      写法：
        try:
            没有异常的代码
        except Exception as result:
            print(result)
        else:
            如果没有异常要执行的代码

    (6)异常的finally: finally--无论是否异常都要执行的代码

    3.异常的传递(异常可以嵌套书写，从外到内)
    4.自定义异常：将不满足程序逻辑要求的代码捕获并抛出异常类对象给用户,异常类继承Exception  自定义异常类--设置抛出异常类--捕获异常类
      语法：抛出自定义异常语法为raise异常类对象
      if len(password) < 3:
        #抛出异常类创建的对象
        raise ShortInputError(len(password),3)



1.异常语法：
try:
    可能发生异常的代码
exception：
    如果出现异常执行的代码
else:
    没有异常执行的代码
finally:
    无论是否异常都要持续的代码

2.捕获代码
except 异常类型：  #指定异常类型  --一个，多个
    代码

except 异常类型 as xx：  #捕获异常描述信息
    代码

3.自定义异常：用户某些操作不符合程序逻辑时，一种报错方式

1.自定义异常类
class 异常类类名(Exception)：  #__init__(self):
    代码

    #设置异常的描述信息
    def __str__(self):
    return ...

抛出异常
raise 异常类名

捕获异常
except Exception as 变量

















'''