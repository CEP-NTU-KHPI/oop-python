def decorator(cls):
    class Wrapper(cls):

        def add(self, a, b):
            return a + b
    return Wrapper

@decorator
class Operations:

    def mul(self, a, b):
        return a * b

if __name__ == '__main__':
    op = Operations()
    print(op.mul(4, 4))
    print(op.add(4, 4))
    print(op)
