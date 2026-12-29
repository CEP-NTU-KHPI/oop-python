# Приклад завершується винятком.
class MyAppException(Exception):
    def __init__(self, *args):
        self.message = args[0] if args else None

    def __str__(self):
        if self.message:
            return f"MyAppException, {self.message}"
        else:
            return "MyAppException has been raised."

class MyAppSpecializedException(MyAppException):
    def __str__(self):
        if self.message:
            return f"MyAppSpecializedException, {self.message}"
        else:
            return "MyAppSpecializedException has been raised."

raise MyAppSpecializedException("Houston, We’ve Had a Problem.")
