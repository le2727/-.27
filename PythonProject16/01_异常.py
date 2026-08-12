#需求：尝试打开test.txt(r),如果文件不存在，只写方式打开w

try:
    f = open("test.txt","r")
except:
    f = open("test.txt","w")