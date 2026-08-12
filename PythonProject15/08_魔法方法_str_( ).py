class Washer():
    def __init__(self,width,height):
        self.width = width
        self.height = height

    def __str__(self):
        return "解释说明：类的说明或对象状态的说明"   #return什么后续就print什么

haier1 = Washer()
print(haier1)