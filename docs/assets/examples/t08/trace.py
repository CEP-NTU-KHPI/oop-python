def decorator_function(f):
    def inner():
        print("Enter in decorator.")
        f()
        print("Exit from decorator.")
    return inner

def do_work():
    print("do work.")

def wait():
    print("wait.")

if __name__ == "__main__":
    do_work = decorator_function(do_work)
    wait = decorator_function(wait)
    do_work()
    wait()
