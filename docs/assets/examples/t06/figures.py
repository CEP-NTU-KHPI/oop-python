from math import pi
class Rectangle:
    def __init__(self, w, h):
        self.__width = w
        self.__height = h

    def get_rectangle_area(self):
        return self.__width * self.__height

class Circle:
    def __init__(self, r):
        self.__radius = r

    def get_circle_area(self):
        return pi * self.__radius ** 2

class Square:
    def __init__(self, a):
        self.__a = a

    def get_area(self):
        return self.__a ** 2
