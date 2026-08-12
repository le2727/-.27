#需求：尝试以r打开文件，如果有异常以r打开文件，最终关闭文件

try:
    f = open("test100.txt","r")
except Exception as result:
    f = open("test100.txt","w")
else:  #没有异常时执行的代码
    print("没有异常真开心")
finally: #有无异常都要执行
    f.close()