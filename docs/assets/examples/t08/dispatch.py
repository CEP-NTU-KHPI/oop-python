# Фрагмент класу Integer, винесений у функцію.
from integer import Integer

def __add__(self, other):
    try:
        return Integer(self._Integer__a + other._Integer__a)
    except (TypeError, AttributeError):
        return NotImplemented
