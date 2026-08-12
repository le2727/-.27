tuple1 = ("aa","bb","cc","bb")
# tuple[0] = "bb"
# print(tuple)  #元组中数据不允许直接修改

tuple2 = ("aa","bb",["cc","dd","ee"],"ff")
tuple2[2][0] = "gg"
print(tuple2)


