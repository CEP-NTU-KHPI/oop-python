class MetaClass(type):
    def __new__(mcs, name, bases, attrs, **extra_kwargs):
        print(f"{mcs} ==> {name}.__new__()")
        return super().__new__(mcs, name, bases, attrs)

    def __init__(cls, name, bases, attrs, **extra_kwargs):
        print(f"{cls} ==> {name}.__init__()")
        super().__init__(name, bases, attrs)

    @classmethod
    def __prepare__(mcs, cls, bases, **extra_kwargs):
        print(f"{mcs} ==> {cls}.__prepare__()")
        return super().__prepare__(cls, bases, **extra_kwargs)

    def __call__(cls, *args, **kwargs):
        print(f"{cls}.__call__()")
        return super().__call__(*args, **kwargs)
