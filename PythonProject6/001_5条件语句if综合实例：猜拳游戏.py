'''
参与游戏的角色：玩家(手动出拳)，电脑(随机出拳)
判断输赢：玩家获胜

1.出拳
玩家：手动输入
电脑：1.固定  2.随机

2.判断输赢
    2.1 玩家获胜
    2.2 平局
    2.3 电脑获胜
'''


import random
computer = random.randint(0,2)   #包含末位数字0,1,2
player =int(input("请输入你要出的拳(0-石头，1-剪刀，2-布)："))
if ((player==0)and(computer==1)) or ((player==1)and(computer==2)) or ((player==2)and(computer==0)):
    print("玩家获胜")
elif computer == player:   #把elif写成了if，程序就会把这里和下面的else看作一起，这里运行不了就运行到else后面去了
    print("平局")
else:
    print("电脑获胜")
