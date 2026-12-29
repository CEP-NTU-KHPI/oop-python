class Foo:
    var = ['Foo'] # атрибут класу

    @classmethod
    def add_var(cls, val):
        cls.var.append(val)

class Bar(Foo): pass

if __name__ == "__main__":
    print(Foo.var)
    b = Bar()
    b.add_var("Bar")
    print(Foo.var)
    print(Bar.var)
    print(b.var)
    print(Foo.__dict__.get("var"))
    print(Bar.__dict__.get("var"))
    print(b.__dict__)
