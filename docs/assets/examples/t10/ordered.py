import collections
class OrderedMetaClass(type):
    @classmethod
    def __prepare__(cls, name, bases, **kwds):
        return collections.OrderedDict()

    def __new__(cls, name, bases, namespace, **kwds):
        result = type.__new__(cls,name,bases,dict(namespace))
        result.members = tuple(namespace)
        return result

class Foo(metaclass=OrderedMetaClass):
    def one(self): pass
    def two(self): pass
    def three(self): pass
    def four(self): pass

if __name__ == "__main__":
    print(Foo.members)
