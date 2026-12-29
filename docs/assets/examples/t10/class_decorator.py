import types
from proxy import timefunc as method_decorator

def class_decorator(cls):
    for name, member in vars(cls).items():
        if isinstance(member, (types.FunctionType)):
            setattr(cls, name, method_decorator(member))
        if isinstance(member, (classmethod, staticmethod)):
            decorated = type(member)(method_decorator(member.__func__))
            setattr(cls, name, decorated)
    return cls
