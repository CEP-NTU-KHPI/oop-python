# Очікуємо AssertionError під час перевірки квадрата.
class Rectangle:
    def __init__(self, height, width):
        self._height = height
        self._width = width

    def get_height(self):
        return self._height

    def set_height(self, val):
        self._height = val

    def get_width(self):
        return self._width

    def set_width(self, val):
        self._width = val

    def area(self):
        return self._height * self._width

class Square(Rectangle):
    def __init__(self, size):
        super().__init__(size, size)

    def set_height(self, val):
        self._height = self._width = val

    def set_width(self, val):
        self._width = self._height = val


def process(r: Rectangle):
    w = r.get_width()
    r.set_height(10)
    assert (w * 10) == r.area(), "Площі не дорівнюють одна одній."

if __name__ == "__main__":
    r = Rectangle(5, 5)
    process(r)
    s = Square (5)
    process(s)
