#需求：查找用户名已经存在
#先回顾刚刚学到的关于判断的函数


#is：判断字符是否存在某个列表中，在就返回True
#is not：判断字符是否不存在某个列表中

name = ["Tom","Lily","Rose"]
n_name = input("请输入你的用户名：")
if n_name in name:
    print(f"用户名{n_name}已存在")
else:
    print(f"用户名{n_name}不存在，可以注册")
    #后期将可以注册的用户名自动加入到原列表中