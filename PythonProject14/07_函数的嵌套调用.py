#两个函数testA和testB  ---在A里面嵌套调用B

























def testB():
    print("B函数开始----")
    print("这是B函数")
    print("B函数结束----")


def testA():
    print("A函数开始----")
    #嵌套调用B
    testB()  #函数先定义后调用，所以在定义完A函数之前定义好B
    print("A函数结束----")

testA()













