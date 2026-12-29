from enum import Enum, unique


@unique
class CarState(Enum):
    IN_MOVE = 0
    IN_STOP = 1


@unique
class Direction(Enum):
    LEFT = 0
    RIGHT = 1
    FORWARD = 2
    BACKWARD = 3


class Car:
    deltaV = 10
    deltaP = 10
    maxSpeed = 100

    def __epower_on(self):
        """Включення двигуна"""
        self.__epower = 10
        print("Команда на включення двигуна.")

    def __epower_off(self):
        """Виключення двигуна"""
        self.__epower = 0
        print("Команда на виключення двигуна.")

    def __epower_increase(self):
        """Збільшення потужності"""
        print("Команда на збільшення потужності двигуна.")
        if self.__epower <= 100 - Car.deltaP:
            self.__epower += Car.deltaP

    def __epower_reduce(self):
        """Зменшення потужності"""
        print("Команда на зменшення потужності двигуна.")
        if self.__epower > Car.deltaP:
            self.__epower -= Car.deltaP

    def __speed_up(self, value):
        """Зміна швидкості"""
        self.__velocity = min(Car.maxSpeed, self.__velocity + value)

    def __speed_down(self, value):
        """Зміна швидкості"""
        self.__velocity = max(0, self.__velocity - value)
        if self.__velocity == 0:
            self.__state = CarState.IN_STOP

    def __calc_state(self):
        """Розрахунок стану"""
        if self.__state == CarState.IN_MOVE and self.__epower > 0:
            return "Автомобіль рухається."
        return "Автомобіль стоїть."

    def __init__(self) -> None:
        """Конструктор класу"""
        self.__velocity = 0
        self.__epower = 0
        self.__state = CarState.IN_STOP
        self.__dir = Direction.FORWARD

    def __str__(self) -> str:
        """Вигляд класу для друку"""
        return f"Швидкість: {self.__velocity}\n" + \
            f"Потужність двигуна: {self.__epower}\n" + \
            f"Стан: {self.__calc_state()}"

    def turn_on(self) -> None:
        """Включити авто"""
        if not self.__epower:
            self.__epower_on()

    def turn_off(self) -> None:
        """Вимкнути автомобіль"""
        self.stop()

    def move(self, dir: Direction) -> None:
        """Почати рух у напрямку dir """
        if not self.__epower:
            return
        self.__dir = dir
        if self.__state == CarState.IN_STOP:
            self.__speed_up(Car.deltaV)
            while self.__epower < 70:
                self.__epower_increase()
                if self.__epower < 70:
                    self.__speed_up(Car.deltaV)
        self.__state = CarState.IN_MOVE

    def speed_up(self) -> None:
        """Прискоритися"""
        if self.__state == CarState.IN_MOVE:
            self.__speed_up(10)

    def speed_down(self) -> None:
        """Зменшити швидкість"""
        self.__speed_down(10)

    def brake(self) -> None:
        """Гальмувати"""
        while self.__velocity > 0:
            self.__epower_reduce()
            self.__speed_down(Car.deltaV)

    def stop(self) -> None:
        """Зупинитися"""
        self.brake()
        self.__epower_off()
        self.__state = CarState.IN_STOP

    def turn(self, dir: Direction) -> None:
        """Повернути у напрямку dir"""
        self.move(dir)

    def state(self) -> CarState:
        """Стан авто"""
        return self.__state


if __name__ == "__main__":
    car = Car()
    car.turn_on()
    car.move(Direction.FORWARD)
    car.speed_up()
    print(car)
    car.brake()
    print(car)
    car.turn_off()
