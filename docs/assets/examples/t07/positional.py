class A(object):
    def __init__(self, a):
        self.a = a

class B(A):
    def __init__(self, b, *args):
        self.b = b
        super().__init__(*args)

class C(A):
    def __init__(self, c, *args):
        self.c = c
        super().__init__(*args)

class D(B, C):
    def __str__(self):
        return f"{self.a} {self.b} {self.c}"
if __name__ == '__main__':
    d = D(1, 2, 3)
    print(D.__mro__)
    print(d)
