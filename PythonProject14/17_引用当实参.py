def info(a):
    print(a)
    print(id(a))

    a+=a   #a=a+a
    print(a)
    print(id(a))

b = 20
info(b)   #info后面括号里的是实参，放真实数据的，现在是用引用来当

print("*"*20)
c = [10,20]
info(c)