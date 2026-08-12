#需求：有三个办公室，8位老师，8位老师随机分配到三个办公室
'''
步骤：
1.准备数据：要准备好三个办公室和8位老师的变量
三个办公室--列表(列表嵌套)
8位老师----列表
2.分配老师到办公室(随机分配)
就是把老师写到办公室的列表中，在后面进行追加
3.验证是否分配完成且正确
'''

import random
i = 1
#1.准备数据:将老师分配到三个办公室中，也就是在办公室的列表后面增加老师名字
teachers = ["A","B","C","D","E","F","G","H"]
offices = [[],[],[]]

#2.将老师分配到办公室进行增加，当然要先将其遍历
for i in teachers:
    num = random.randint(0,2)
    offices[num].append(i)
#print(offices)  #print不跟着for一块转！！！！将老师分配好了对应的办公室

for office in offices:
    print(f"办公室{i}有{len(office)}人，这些人是：")
    for name in office:
        print(name)





















# import random
# i=1
# #1.准备数据
# teachers = ["A","B","C","D","E","F","G","H"]
# offices = [[],[],[]]
# #2.将老师随机分配到不同办公室 -->就是在办公室列表后面append
# #先遍历老师的姓名
# for name in teachers:
#     #将老师的名字添加到不同的办公室列表中
#     num = random.randint(0,2)
#     offices[num].append(name)
# # print(offices)
#
# #3.进行简单的增加
# #一个一个办公室来分析对应有多少人及姓名
# for office in offices:  #遍历大列表offices，得到第一个子列表的数据然后输出
#     print(f"办公室{i}有{len(office)}人,姓名是:")
#     for name in office:   #遍历小列表
#         print(name)
#     i += 1













#
# import random
# #1.准备数据：3个办公室和8位老师
# teachers = ["A","B","C","D","E","F","G","H"]
# offices = [[],[],[]]
# i=1
# #2.将八位老师随机分配至3个办公室，首先就是获取到每个老师的名字--->循环遍历
# for name in teachers:  #现在i里面就都有老师的名字了
#     #xx[某个下标] -- 不能指定是某个下标，是要随机
#     num = random.randint(0,2)
#     offices[num].append(name)
# # print(offices)
#
# #3.3.验证是否分配完成且正确  --->一个一个打印列表，将其遍历
# for office in offices:  #office里面是一整个大列表，而offices里面是遍历来的一个小列表
#     #打印办公室人数
#     print(f"办公室{i}的人数有{len(office)}人，且老师的名字为：")
#     for name in office:  #遍历子列表即可
#         print(name)
#     i += 1   #如果把此和print统一缩进会在print后i加一，不是我需要的，有此缩进是等for遍历完成后再自加1