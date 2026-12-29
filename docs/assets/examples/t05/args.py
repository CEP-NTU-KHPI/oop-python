class A:
    def __init__(self, a1, a2):
        self.__vars = [a1, a2]

    def __str__(self) -> str:
        return f"A: {self.__vars} "

class B(A):
    def __init__(self, b1, b2, *args):
        self.__dic = {'key1': b1, 'key2': b2}
        super().__init__(*args)

    def __str__(self) -> str:
        return super().__str__() + f"B: {self.__dic} "

class C(B):
    def __init__(self, c, *args):
        self.__c = c
        super().__init__(*args)

    def __str__(self) -> str:
        return super().__str__() + f"C: {self.__c} "

if __name__ == "__main__":
    c = C(1, 2, 3, 4, 5)
    print(c)
