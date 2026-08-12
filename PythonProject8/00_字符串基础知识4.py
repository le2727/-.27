'''
一.字符串
1.字符串数据类型使用广泛：input接收的都是，爬虫爬的都是字符串，文件读取写入都是字符串
2.字符串特征：‘Tom’ "Rose"  '''Jack''' “”“I am Tom”“”  都是字符串，三引号换行，输出也会换行
3.字符串输出：%s 和 f"{}"
4.字符串输入：input
5.下标(索引)：即编号，快速精确找到某个字符数据， 从0开始顺序分配编号
  语法：
  序列名[ 下标 ]     # print(a[0])
6.切片： 快速找到某段字符数据
  语法：
  序列名[开始位置 ： 结束位置 ：步长]   # print(a[1:5])
  #不包含结束位置，步长默认为1，
  #不写开始默认从0开始，不写结束默认到最后，都不写选取所有数；
  #负数倒序向前选取       12345678 选取[-4:-1] --> 567 不包含末项的-1
  #如果选取方向(下标开始到结束的方向) 和 步长的方向冲突，则无法选取数据 [-4:-1:-1]x不可行
                                                          [-1:-4:-1]√可行，方向不冲突
7.常用操作方法：(名字，作用，参数传递方式)   #子串：字符串中的部分字符 
 √(1)查找：查找子串在字符串中的位置（下标）或出现的次数
 √find():检测某个子串是否包含在这个字符串中，如果在返回这个子串开始的位置下标，否则则返回-1
     字符串序列.find(子串，开始位置下标，结束位置下标)  #开始和结束位置省略表示在整个字符串序列查找
      #str.find("a")      #只输出查找到的第一个位置
 √index():检测某个子串是否包含在这个字符串中，如果在返回这个子串开始的位置下标，否则则报错
  count():返回子串在字符串中的出现次数，不在返回0
  rfind():查找方向为右侧开始   #输出的下标仍是从左往右的顺序
  rindex():查找方向为右侧开始
    
  (2)修改：通过函数形式修改字符串中的数据
  replace():替换
      字符串序列.replace(旧子串，新子串，替换次数) #替换数字超出会替换全部，默认替换全部
      new_str1 = str.replace("and","he",9)
      print(new_str1)   
      #replace函数有返回值，返回值是修改后的字符串,而不是原数据被修改，print原来的变量名仍然是原来的数据  --->字符串是不可变数据类型
      数据按照是否可以改变划分为 可变类型 和 不可变类型(原数据没有被修改)
      
  split():分割，返回列表
      字符串序列.split(分割字符，分割字符出现的次数)      #会丢失分割字符
      new_str2 = str.split("and",1)  #切割次数，切割后的部分是次数+1
      print(new_str2)

  join():合并列表里面的字符串数据为一个大字符串
      字符或子串(合并方式).join(多字符串序列)
      new_ = "...".join(i)
      print(new_)   #a...b...c
  
  capitalize():只将字符串第一个字符转换成大写，其他都小写(只转一个符)
      new_str2 = str.capitalize()
      print(new_str2)      #Hello world and itcast and itheima and python
  title():将字符串每个单词首字母转换成大写
      new_str3 = str.title()
      print(new_str3)    #Hello World And Itcast And Itheima And Python
  lower():将字符串中所有大写转小写
      new_str4 = str.lower()
  upper():将字符串中所有小写转大写
      new_str5 = str.upper()
      
  lstrip():删除字符串左侧空白
      new_str6 = str.lstrip()
  rstrip():删除字符串右侧空白
      new_str7 = str.rstrip()
  strip():删除字符串两侧
      new_str8 = str.strip() 
  
  ljust():左对齐并可以填充新字符串
      字符串序列.ljust(长度，填充字符)
      my_str = "hello"
      new_sttr7 = my_str.ljust(10,".")  #只能使用.
      print(new_sttr7)     #hello.....
  rjust():右对齐并可以填充新字符串
  center():居中对齐并可以填充新字符，语法与just()相同
  
  (3)判断：判断真假，返回值是True或者False
  startswith():检查是否以指定子串开头，是返True,不是返False
      字符串序列.starts with(子串，开始位置下标，结束位置下标)
      str1 = str.startswith("a")
      print(str1)    #False
  endswith():检查是否以指定字符串结尾
      字符串序列.endswith(子串，开始位置，结束位置)
      str1 = str.endswith("on")
      print(str1)    #True
  isalpha():字符串都是字母则返回True
  isdigit():字符串只包含数字则返回True
  isalnum():所有字符都是字母或数字或组合则返回True
  isspace():字符中只包含空白则返回True


'''