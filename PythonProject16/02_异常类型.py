#NameError
# print(num)


#ZeroDivisionError
#print(1/0)


#捕获异常类型
try:
    print(num)
except NameError:
    print("有错误")


#捕获多个异常类型
try:
    print(num)
except (NameError,ZeroDivisionError):
    print("有错误")

#捕获异常描述信息
try:
    print(num)
except (NameError,ZeroDivisionError) as result:
    print(result)

#捕获所有异常
try:
    print(num)
except Exception as result:
    print(result)
