import time
import types
from proxy import timefunc

class Timed(type):
    def __new__(cls, name, bases, attr):
        print(name)
        for key, value in attr.items():
            # instance methods
            if type(value) in [types.FunctionType]:
                attr[key] = timefunc(value)
            # class and static methods
            if type(value) in (staticmethod, classmethod):
                attr[key] = type(value)(timefunc(value.__func__))
        return super().__new__(cls, name, bases, attr)

class Calc(metaclass=Timed):
    @classmethod
    def classmethod_add(cls, a, b):
        time.sleep(1/5.)
        res = a + b
        return res

    @staticmethod
    def staticmethod_add(a, b):
        time.sleep(1/3.)
        res = a + b
        return res

    def instance_add(self, a, b):
        time.sleep(2/3)
        res = a + b
        return res
if __name__ == "__main__":
    add = Calc()
    add.instance_add(2, 3)
    add.classmethod_add(2, 3)
    add.staticmethod_add(2,3)
