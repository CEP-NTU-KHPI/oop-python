def add(const):
    def inner(value):
        return const + value
    return inner

if __name__ == "__main__":
    add2 = add(2)
    print(add2(5))
    add7 = add(7)
    print(add7(5))
