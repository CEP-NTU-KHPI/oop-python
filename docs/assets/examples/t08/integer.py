class Integer:
    def __init__(self, a):
        self.__a = a

    def __add__(self, other):
        return Integer(self.__a + other.__a)

    def __radd__(self, other):
        return self + other

    def __str__(self):
        return str(self.__a)

if __name__ == "__main__":
    i = Integer(10)
    j = Integer(20)
    print(f"{i} + {j} = {i+j}")
    print(f"{j} + {i} = {j+i}")
