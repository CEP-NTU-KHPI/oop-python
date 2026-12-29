class A:
    def __init__(self, a1, a2):
        self.__vars = [a1, a2]

    def __str__(self) -> str:
        return f"A: {self.__vars} "

class B(A):
    def __init__(self, b1, b2, **kwargs):
        self.__dic = {'key1': b1, 'key2': b2}
        super().__init__(**kwargs)

    def __str__(self) -> str:
        return super().__str__() + f"B: {self.__dic} "

class C(B):
    def __init__(self, c, **kwargs):
        self.__c = c
        super().__init__(**kwargs)

    def __str__(self) -> str:
        return super().__str__() + f"C: {self.__c} "

if __name__ == "__main__":
    c = C(a1=1, b1=2, c=3, a2=4, b2=5)
    print(c)
