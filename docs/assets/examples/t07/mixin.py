class A:
    def __init__(self, var=100):
        self.__var = var

    @property
    def var(self):
        return self.__var

class B(A) : pass

class C(A) : pass

class Mixin:
    def print_var(self):
        print(self.__class__.__name__, "::" ,self.var)

class D(Mixin, B): pass
class E(Mixin, C): pass

if __name__ == '__main__':
    D().print_var()
    E(50).print_var()
