'''
1.准备数据
2.格式化符号输出数据

'''
name = "Tom"
age = 20
weight = 45.5
stu_id = 1
stu_id2 = 1000

#1.今年我的年龄是19岁
print("今年我的年龄是%d岁" % age)

#2.我的名字是x
print("我的名字是%s" % name)
#3.我的体重是x公斤
print("我的体重是%.2f公斤" % weight)

#4.我的学号是1
print("我的学号是%d" % stu_id)

#4.1 我的学号是001
print("我的学号是%03d" % stu_id)


#5.我的名字是tom，今年20岁了
print("我的名字是%s,今年%d岁了" % (name,age))

#5.1 我的名字是tom，明年21岁了
print("我的名字是%s,明年%d岁了" % (name,age+1))

#6.我的名字是tom，今年20岁了，体重45.5公斤，学号是1
print("我的名字是%s,今年%d,体重%.2f,学号是%d" % (name,age,weight,stu_id))



# print("今年我的年龄是%d岁" % age)
# print("我的名字是%s" % name)
# print("我的体重是%.2f公斤" % weight)    #浮点数会有偏差，保留两位小数  %.2f
# print("我的学号是%d" % stu_id)
# print("我的学号是%03d" % stu_id)   #显示位数，不足以0补齐，多则原样输出
# print("我的名字是%s , 今年%d岁了" % (name,age))
# print("我的名字是%s,明年%d岁" % (name,age+1))
# print("我的名字是%s,今年%d,体重%.2f,学号是%06d" % (name,age,weight,stu_id))