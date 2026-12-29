from laptop import Laptop

if __name__ == "__main__":
    print("Крок 1. Створення об'єктів.")
    laptop = Laptop()
    print(laptop.state())
    print("Крок 2. Вмикання ноутбука.")
    laptop.on()
    print(laptop.state())
    print("Крок 3. Вимикання ноутбука.")
    laptop.off()
    print(laptop.state())
    print("Крок 4. Видалення об'єкта.")
    del laptop
    print(laptop.state())
