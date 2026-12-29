def greeting(name):
    enclosed_name = name
    def inner():
        print(f"Hello, {enclosed_name}")

    return inner

if __name__ == "__main__":
    a = greeting("Оксана")
    a()
    b = greeting("Володимир")
    b()
