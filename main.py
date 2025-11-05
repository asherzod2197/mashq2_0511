class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

    @area.setter
    def area(self, value):
        if self.height == 0:
            raise ValueError("Height nol bo‘lishi mumkin emas")
        self.width = value / self.height


r1 = Rectangle(4, 5)
print(r1.area) 

r1.area = 40
print(r1.width)  
print(r1.height)
