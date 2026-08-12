#(局部变量)定义一个函数，声明一个变量，函数体内部访问一次，函数体外部访问一次
#(全局变量)定义一个函数
#修改testC全局变量b的值为200

















# def testA():
#     a = 100
#     print(a)   #函数体内部访问，可以访问到
#
# testA()
# #print(a)  #a是函数内部的变量，在函数外部访问，无法访问  ---a是局部变量


b = 100
print(b)

def testB():
    print(b)

def testC():
    # b = 200   #直接修改a=200,修改的是局部变量
    # print(b)

    #修改全局变量的值为200，就要进行声明global
    global b
    b = 200
    print(b)


testB()
testC()
print(b)  #print只能访问到全局变量的值，结果仍然是100说明200是局部变量
            #增加global后修改b的值，print输出的值也变成了200，说明了修改全部变量