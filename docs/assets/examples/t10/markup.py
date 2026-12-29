from abc import ABCMeta, abstractmethod

class decorator(metaclass=ABCMeta):

    def __init__(self):
        self.func = None

    def __call__(self, func):
        self.func = func
        return self.call

    @abstractmethod
    def call(self, *args, **kwargs):
        return self.func(*args, **kwargs)


class bold(decorator):
    def call(self):
        return f"<b>{self.func()}</b>"

class italic(decorator):
    def call(self):
        return f"<i>{self.func()}</i>"

@bold()
@italic()
def foo():
    return f"'{foo.__name__}'"

if __name__ == "__main__":
    print(foo())
