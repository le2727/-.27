#1.尝试只读方式打开test.txt文件，如果文件存在则读取文件内容，不存在则提示用户
#2.读取内容要求：尝试循环读取内容，读取过程中如果检测到用户意外终止程序，则except捕获异常并提示用户


import time
try:
    f = open("test100.txt")
        #尝试循环读取内容
    try:
        while True:
            con = f.readline()  #使用readline函数逐一读取
            #如果读取完成退出循环
            if len(con) == 0:
                break

            time.sleep(3)
            print(con)    #只有这些会陷入死循环，要在适当时候退出循环

    except:
        #按了ctrl+c结束终止的键
        print("检测到意外终止程序")
except:
    print("没有这个文件")

