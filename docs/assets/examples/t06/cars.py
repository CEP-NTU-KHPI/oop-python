class FuelCar():
    def start(self):
        print("FuelCar is starting...")

class ElectricCar():
    def start(self):
        print("ElectricCar is starting...")

class HybridCar(ElectricCar):
    def start(self):
        print("HybridCar is starting...")

if __name__ == '__main__':
    cars = [FuelCar(), ElectricCar(), HybridCar()]
    for car in cars:
        car.start()
