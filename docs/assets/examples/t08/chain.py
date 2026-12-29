from integer import Integer
from mixed_add import __add__

Integer.__add__ = __add__

i = Integer(10)
j = Integer(20)
m = i + j + 40
print(m)
