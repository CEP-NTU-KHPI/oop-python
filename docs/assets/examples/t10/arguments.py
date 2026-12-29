from functools import wraps

def decorator(n=5):
    '''Приймає аргумент та передає його далі'''
    def _decorator(func):
        '''Приймає функцію'''
        @wraps(func)
        def wrapper(*args, **kwargs):
            '''Приймає аргументи функції'''
            print(f"Do something with arg 'n={n}'")
            print(f"Do something before function call.")
            res =  func(*args, **kwargs)
            print(f"Do something after function call.")
            return res
        return wrapper
    return _decorator

@decorator()
def foo(a, b):
    print(f"==> function '{foo.__name__}' called...")
    return a + b

@decorator(10)
def bar(a, b):
    print(f"==> function '{bar.__name__}' called...")
    return a + b

if __name__ == "__main__":
    print(foo(5,10))
    print(bar(5,10))
