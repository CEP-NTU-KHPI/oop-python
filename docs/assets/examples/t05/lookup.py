class A:
    def print(self):
        print(f"called from {type(self).__name__} class A, method print()")

class B(A): ...

class C(B):
    def print(self):
        print(f"called from {type(self).__name__} class C, method print()")

class D(B): ...

if __name__ == "__main__":
    c = C()
    c.print()
    d = D()
    d.print()
