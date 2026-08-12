glo_num = 100
def testA():
    global glo_num   #声明全局变量
    glo_num = 200    #修改全局变量
def testB():
    print(glo_num)
testA()
testB()


#返回值作为参数传递
def test1():
    return 31
def test2(num):   #把数据31作为参数传入--要有形参
    print(num)

#拿到test1的返回值，把返回值传入test2---调用
result = test1()
test2(result)