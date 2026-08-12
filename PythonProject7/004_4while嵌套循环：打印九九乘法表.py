'''
1.三角形打印
2.修改输出的数字运算即可
'''
'''
1.打印1个表达式
2.一行打印多个表达式---每行的个数与行号相等 i <= j  --不换行
3.打印多行：在外面加while循环将一行表达式循环打印九次 ---换行
'''
j = 1
while j < 9:
    i = 1
    while i <= j:
        print(f"{i}*{j}={i*j}",end="\t")
        i += 1
    print()
    j += 1





# j = 1
# while j <= 9:
#     i = 1
#     while i <= j:
#         print(f"{i}*{j}={i*j}",end="\t")
#         i += 1
#     print()
#     j += 1
