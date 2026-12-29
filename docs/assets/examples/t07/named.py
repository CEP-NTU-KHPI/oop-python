class A(object):
    def __init__(self, a):
        self.a = a

class B(A):
    def __init__(self, b, **kwargs):
        self.b = b
        super().__init__(**kwargs)

class C(A):
    def __init__(self, c, **kwargs):
        self.c = c
        super().__init__(**kwargs)

class D(B, C):
    def __init__(self, a,b,c):
        super().__init__(a=a, b=b, c=c)
    def __str__(self):
        return f"a={self.a} b={self.b} c={self.c}"

if __name__ == '__main__':
    d = D(1, 2, 3)
    print(d)
