#方法一：
#1.导入:import 包名.模块名
#2.调用:包名.模块名.功能()

#导入mypackage包下的模块1，使用这个模块内的info_print1函数
# import mypackage.my_module1
# mypackage.my_module1.info_print()

#方法二:
#先在__init__()中添加__all__ = []
#导入:from 包名 import
#调用:模块名.功能()

from mypackage import *
my_module1.info_print()