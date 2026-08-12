# help(len)   #help函数的作用：查看函数的说明文档（函数的解释说明的信息）

def sum_func(a,b):
    """求和函数"""
    return a+b

help(sum_func)

#函数的说明文档的高级使用
def sum_num(a,b):
    """
    求和函数
    :param a: 参数1
    :param b: 参数2
    :return: 返回值
    """
    return a+b
help(sum_num)