import time
from functools import wraps
# Скопіюйте timer.py з додатка Е до каталогу програми.
from timer import Timer

def timefunc(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        with Timer() as timer:
            result = fn(*args, **kwargs)
        print(f"Executing of {fn.__name__} took {timer.elapsed} seconds." )
        return result
    return wrapper

def elapsed_time(cls):
    class ElapsedTime:
        def __new__(cls, *args, **kwargs):
            print(f"{cls.__name__} called.")
            return super().__new__(cls)

        def __init__(self, *args, **kwargs):
            self._obj = cls(*args, **kwargs)

        def __getattribute__(self, attribute):
            # prevent recursion calls
            try:
                attr = super().__getattribute__(attribute)
            except AttributeError:
                pass
            else:
                return attr
            # decorate bound methods
            attr = getattr(self._obj, attribute)
            if isinstance(attr, type(self.__init__)):
                print(f"debug: {attr} will be decorated.")
                return timefunc(attr)
            else:
                return attr

    return ElapsedTime

@elapsed_time
class Calc():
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
