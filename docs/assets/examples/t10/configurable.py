from functools import wraps

class decorator:

    def __init__(self, param=5) -> None:
        self.n = param

    def __call__(self, func):
        print(f"Using of the decorator parameter 'param={self.n}'")
        @wraps(func)
        def wrapper(*args, **kwargs):
            print(f"Prepare to function call.")
            rez = func(*args, **kwargs)
            print(f"After function call.")
            return rez
        return wrapper

@decorator()
def foo(a, b):
    print(f"==> function '{foo.__name__}' called...")
    return a + b

if __name__ == "__main__":
    print(foo(3,4))
