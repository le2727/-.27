class Washer():
    def wash(self):
        print("能洗衣服")
        print(self)

haier = Washer()    #创建对象
#添加属性
haier.width = 800
haier.height = 600

#获取属性
print(f"haier1洗衣机的宽度是{haier.width}")
print(f"haier1洗衣机的高度是{haier.height}")