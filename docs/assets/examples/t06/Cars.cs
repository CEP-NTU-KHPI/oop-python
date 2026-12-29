using System;
namespace Theme6
{
    abstract class Car { public abstract void Start(); }

    class ElectricCar : Car {
        public override void Start() { Console.WriteLine("ElectricCar is starting..."); }
    }

    class HybridCar : ElectricCar
    {
        public override void Start() { Console.WriteLine("HybridCar is starting..."); }
    }

    class FuelCar : Car {
        public override void Start() { Console.WriteLine("FuelCar is starting..."); } }
    class Program {
        static void Main(string[] args) {
            // створюємо масив автомобілів
            Car[] cars = { new FuelCar(), new ElectricCar(), new HybridCar() };
            // тут реалізовано поліморфізм підтипів,
            // використовується посилання
            // на базовий абстрактний тип Car
            foreach (Car car in cars) {
                car.Start();
            }
        }
    }
}
