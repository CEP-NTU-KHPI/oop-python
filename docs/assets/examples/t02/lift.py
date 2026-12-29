class Lift:
    """
    Приклад реалізації класу Ліфт
    """

    def __init__(self, max_load) -> None:
        self.__max_load = max_load
        self.__floor = 1
        self.__current_floor = 1
        self.__load = 0
        self.__in_service = True
        self.__is_open = False

    def __str__(self) -> str:
        msg = "порожній" if self.__load == 0 else f"навантажений {self.__load} кг"
        return f"Ліфт стоїть на {self.__current_floor} поверсі {msg}."

    def __check(self) -> None:
        if self.__load > self.__max_load:
            self.__in_service = False
            self.__is_open = True
        else:
            self.__in_service = True
            self.__is_open = True

    def __operate(self, op) -> None:
        if self.__in_service:
            print (f"Виконую: '{op}'")
            if op in ("up", "down"):
                self.__current_floor = self.__floor
        else:
            print ("Аварійний стан.")

    def up(self) -> None:
        if not self.__in_service:
            print("Аварійний стан.")
            return
        self.close()
        self.__operate("up")
        self.open()
        self.close()
        self.__load = 0

    def down(self) -> None:
        if not self.__in_service:
            print("Аварійний стан.")
            return
        self.close()
        self.__operate("down")
        self.open()
        self.close()
        self.__load = 0

    def open(self) -> None:
        if not self.__is_open:
            self.__operate("open")
            self.__is_open = True

    def close(self) -> None:
        if self.__is_open and self.__in_service:
            self.__operate("close")
            self.__is_open = False

    def call(self, floor) -> None:
        self.__floor = floor

    def load(self, weight: float):
        print(f"Нове навантаження: {weight}")
        self.__load = weight
        self.__check()
