class Shape:
    def area(self):
        raise NotImplementedError

class Rectangle(Shape):
    def __init__(self, height, width):
        self.height = height
        self.width = width

    def area(self):
        return self.height * self.width

class Square(Shape):
    def __init__(self, size):
        self.size = size

    def area(self):
        return self.size ** 2
