""" Q9. Demonstrate polymorphism using a function that behaves differently for objects of
Circle and Rectangle classes. Use private variables to show data hiding. """

import math


class Shape:
    def area(self):
        pass 

class Circle(Shape):
    def __init__(self, radius):
        self.__radius = radius  

    def area(self):
        return math.pi * (self.__radius ** 2)

    def display(self):
        print(f"Circle with radius = {self.__radius}")


# Derived class 2: Rectangle
class Rectangle(Shape):
    def __init__(self, length, width):
        self.__length = length   
        self.__width = width    

    def area(self):
        return self.__length * self.__width

    def display(self):
        print(f"Rectangle with length = {self.__length} and width = {self.__width}")



def show_area(shape):
    """
    This function behaves differently based on
    the type of object passed (Circle or Rectangle).
    """
    shape.display()
    print(f"Area = {shape.area():.2f}")
    print("---------------------------------")



c = Circle(7)
r = Rectangle(5, 3)

show_area(c)
show_area(r)
