class Foo:
    var = 100

class Bar(Foo): pass

if __name__ == "__main__":
    f = Foo()
    g = Bar()
    print(f.var, g.var)
    print(Foo.__dict__.get("var"))
    print(Bar.__dict__.get("var"))
    print(f.__dict__, g.__dict__)
    # автоматично додається новий атрибут класу
    Bar.var = 300
    print(f.var, g.var)
    print(Foo.__dict__.get("var"))
    print(Bar.__dict__.get("var"))
    print(f.__dict__, g.__dict__)
    # автоматично додається новий атрибут екземпляру
    g.var = 100
    print(f.var, g.var)
    print(Foo.__dict__.get("var"))
    print(Bar.__dict__.get("var"))
    print(f.__dict__, g.__dict__)
