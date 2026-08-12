#坐公交；如果有钱可以上车，没钱不能上车；上车后如果有空座可以坐下，没有空座就要站着

money  = 0
seat = 2
if money >= 1:
    print("可以上车")
    if seat >= 1:
        print("有空座，可以坐下")
    else:
        print("没有座位，先站一小会吧")

else:
    print("不可以上车")

