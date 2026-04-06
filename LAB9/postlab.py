import math

class Shape:
    @property
    def area(self): raise NotImplementedError

class Circle(Shape):
    def __init__(self,r): self.r=r
    @property
    def area(self): return round(math.pi*self.r**2,2)

class Rectangle(Shape):
    def __init__(self,w,h): self.w,self.h=w,h
    @property
    def area(self): return self.w*self.h

class Square(Rectangle):
    def __init__(self,s): super().__init__(s,s)

for s in [Circle(5),Rectangle(4,6),Square(3)]:
    print(f"{s.__class__.__name__}: area={s.area}")
