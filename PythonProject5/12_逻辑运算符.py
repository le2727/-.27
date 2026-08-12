a = 0
b = 2
c = 3
print((c > b)and(a > b))    #v and x = x
print((a > b) and (c > b))   #x and v = x


print((2>1) or (1>2))
print((3 > 4) or (2 > 3))

print(not(2>1))


#数字之间逻辑运算
print( 0 and 2)  #全真才为真。0为假，所以输出为假0
print( 2 and 3)  #全真才为真。全真则返后，全假返前
print( 0 or 2)   #一真则为真，0为假，返回真
print( 2 or 3)   #一真则为真，全真返前，全假返后
print( 0 and 0.0) #一假全假，返回0
print( 0 or 0.0)  #真占主导全假返后