# Приклад завершується винятком.
class FooType(type):
    def __new__(cls, name="Undefined", bases=(), attr=None):
        print (f"Allocating resources for class: {name}.")
        return super().__new__(cls, name, bases, {} if attr is None else attr)

    def __init__(cls, name="Undefined", bases=(), attr=None):
        print (f"Configuring class: {name}")
        super().__init__(name, bases, {} if attr is None else attr)

if __name__ == "__main__":
    # створення нових класів
    Foo = FooType('Foo',(),{'foo':lambda self:'In foo()'})
    Bar = FooType('Bar',(),{'foo':lambda self:'In bar()'})
    FooBar = FooType()
    # створення об'єктів
    f = Foo()
    b = Bar()
    fb = FooBar()
    # робота із об'єктами
    print(f.foo())
    print(b.foo())
    print(fb.foo())
