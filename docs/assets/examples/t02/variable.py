class A:
    variable = 0          
    def __init__(self):
        self.variable += 1
        A.variable += 1

if __name__ == "__main__":
    for i in range(0,5):
        a = A()
        print(i, A.variable, a.variable)
    print(A.__dict__)
    print(A().__dict__)
