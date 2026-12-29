# Фрагмент класу Integer, винесений у функцію.
from integer import Integer

def __add__(self, other):
    if isinstance(other, int):
        other = Integer(other)
    return Integer(self._Integer__a + other._Integer__a)
