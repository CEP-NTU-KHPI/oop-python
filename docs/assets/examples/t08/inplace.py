# Фрагмент класу Integer, винесений у функцію.
from integer import Integer

def __iadd__(self, other):
    self._Integer__a = self._Integer__a + other._Integer__a
    return self
