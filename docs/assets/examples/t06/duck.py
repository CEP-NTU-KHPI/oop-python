class Duck:
    def swim_quack(self):
        print("Я качка, я можу плавати та крякати.")

class RoboticDuck:
    def swim_quack(self):
        print("Я робот-качка, я можу плавати та крякати.")

class Fish:
    def swim(self):
        print("Я риба, я можу плавати, але не можу крякати.")

def duck_testing(animal):
    animal.swim_quack()

if __name__ == '__main__':
    duck_testing(Duck())
    duck_testing(RoboticDuck())
    # Очікуємо AttributeError: у Fish немає методу swim_quack().
    duck_testing(Fish())
