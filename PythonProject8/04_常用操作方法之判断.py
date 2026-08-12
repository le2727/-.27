str = "hello world and itcast and itheima and python"

#startswith:检查是否以某个指定字符串开头，是则返回True不是则返回False
str1 = str.startswith("a")
print(str1)

#endswith():检查是否以某个指定字符串结尾
str1 = str.endswith("on")
print(str1)

#isalpha():有字符且都是字母
str1 = str.isalpha()
print(str1)     #包含空格返回False

#isdigit():都是数字
str1 = str.isdigit()
print(str1)
print('----------------------------')
num = "1234567"
num1 = num.isdigit()
print(num1)

#isalnum():都是字母与数字组合
num2 = num.isalnum()
print(num2)