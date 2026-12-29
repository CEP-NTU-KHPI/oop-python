from lift import Lift

if __name__ == "__main__":
    # створюємо екземпляр класу
    lift = Lift(250)
    print(lift)
    # моделюємо роботу
    lift.call(5)
    lift.open()
    lift.load(125)
    lift.close()
    lift.up()
    print(lift)
    lift.call(2)
    # аварія
    lift.load(300)
    lift.down()
    print(lift)
    # аварію усунено
    lift.load(100)
    lift.down()
    print(lift)
