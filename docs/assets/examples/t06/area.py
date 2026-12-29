from uniform import Rectangle, Circle, Square

def get_area(obj):
    return obj.get_area()

if __name__ == '__main__':
    rect1 = Rectangle(5,5)
    circ1 = Circle(2)
    sq1 = Square(7)
    print(get_area(rect1))
    print(get_area(circ1))
    print(get_area(sq1))
