class Foo:
    def __init__(self, x):
        self.__variable = x
    
    @property
    def x(self):
        return self.__variable
    
    @x.setter
    def x(self, x):
        self.__variable = x
    
if __name__ == "__main__":
    foo = Foo(5)
    print(foo.x)
    foo.x = 10
    print(foo.x)
