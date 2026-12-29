from functools import update_wrapper
class decor():

    def __init__(self, func):
        self.func = func
        # для збереження атрибутів функції, що декорується
        update_wrapper(self, func)

    def __call__(self):
        print(f"Before a '{self.func.__name__}' function call.")
        self.func()
        print(f"After a '{self.func.__name__}' function call.")

@decor
def foo():
    print(f"inside 'foo'")

if __name__ == "__main__":
    foo()
