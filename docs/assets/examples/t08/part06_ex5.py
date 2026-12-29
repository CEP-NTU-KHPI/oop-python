from integer import Integer
from dispatch import __add__

Integer.__add__ = __add__

# Приклад завершується винятком.
i = Integer(10)
j = i + 10
