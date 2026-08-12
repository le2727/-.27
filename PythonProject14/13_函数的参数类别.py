#位置参数

# def user_info(name,age,gender):
#     print(f"你的名字是{name}.你的年龄是{age},你的性别是{gender}")

# user_info("Tom","男",20)

#关键字参数
# user_info("Rose",gender="男",age=22)

#默认参数(缺省参数)
# def user2_info(name,age,gender="男"):
#     print(f"你的名字是{name}.你的年龄是{age},你的性别是{gender}")
#
# user2_info("Rose",age=20)  #位置函数必须在最前面,当关键字函数被定义了时可以不再定义
# user2_info("Rose",age=20,gender="male")  #会修改


# #不定长参数
# #包裹位置传递
# def user3_info(*args):
#     print(args)
#
# user3_info("Tom")  #参数位置都可以
# user3_info("Tom",20,"男","益阳市第十七中学")

#包裹关键字参数
def user4_info(**kwargs):
    print(kwargs)

user4_info(name="lily",age=20)