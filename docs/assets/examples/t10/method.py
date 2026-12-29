from functools import wraps

def decorator(func):
    @wraps(func)
    def wrapper(*args):
        return func(*args)
    return wrapper

class Example:
    @classmethod
    @decorator
    def method(cls, *args):
        return cls.__name__, args

print(Example.method(1, 2))
