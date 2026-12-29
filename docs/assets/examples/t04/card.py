class SwipeCard:
    def __init__(self, card_id):
        self.__card_id = card_id

    def swipe(self):
        return self.__card_id

class Manager:
    def __init__(self, name, surname):
        self.__name = name
        self.__surname = surname

    def logon(self, card: SwipeCard):
        print("Registered login:")
        print(f"Employee ID: {card.swipe()}")
        print(f"Employee name: {self.name()}")

    def name(self):
        return f"{self.__name} {self.__surname}"

manager = Manager("Petro", "Petrenko")
manager_card = SwipeCard("000123000777")
manager.logon(manager_card)
