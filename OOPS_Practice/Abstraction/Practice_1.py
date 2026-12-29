from abc import ABC,abstractmethod
import math
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth

    def area(self):
        if(self.length>0 and self.breadth>0):
            print(f"Rectangle area is {self.length*self.breadth}")
            return True
        else:
            print("Invalid values")
            return False

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        if(self.radius>0):
            print(f"Area of a circle is {math.pi*self.radius*self.radius}")
            return True
        else:
            print("Invalid Values")
            return False

R1=Rectangle(5,10)
R1.area()
C1=Circle(10)
C1.area()
# S1=Shape() 
