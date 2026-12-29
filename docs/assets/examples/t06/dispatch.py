from figures import Rectangle, Circle, Square

def get_area(obj):
    if isinstance(obj, Rectangle):
        return obj.get_rectangle_area()
    else:
        return obj.get_circle_area()

if __name__ == '__main__':
    rect1 = Rectangle(5,5)
    circ1 = Circle(2)

    print(get_area(rect1))
    print(get_area(circ1))
