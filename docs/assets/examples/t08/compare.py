from integer import Integer
from equal import __eq__

Integer.__eq__ = __eq__

# Приклад завершується винятком.
i = Integer(10)
j = Integer(10)
print(i == j)
print(i == Integer(10))
print(i == 5)
