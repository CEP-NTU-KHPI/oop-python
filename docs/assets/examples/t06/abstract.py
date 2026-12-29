from abc import ABC, abstractmethod
class Car(ABC):
    @abstractmethod
    def start(self):
        """abstract method"""


class FuelCar(Car):
    def start(self):
        print("FuelCar is starting...")

class ElectricCar(Car):
    def start(self):
        print("ElectricCar is starting...")

class HybridCar(ElectricCar):
    def start(self):
        print("HybridCar is starting...")


# реалізація поліморфізму
cars = [FuelCar(), ElectricCar(), HybridCar()]
for car in cars:
    car.start()
