# Фрагмент класу Integer, винесений у функцію.
def __ne__(self, other):
    result = self.__eq__(other)
    if result is NotImplemented:
        return NotImplemented
    return not result
