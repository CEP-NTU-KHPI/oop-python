namespace = {"foo": lambda self: "In foo()"}

def foo(self):
    return "In foo()"

assert namespace["foo"](None) == foo(None)
