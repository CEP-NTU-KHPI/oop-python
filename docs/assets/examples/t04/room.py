class Furniture:
    def __init__(self):
        self.__parts = []
    
    def __str__(self):
        return f"Меблі складаються із: {self.__parts}"
    
    def add_item(self, part):
        self.__parts.extend([part])

    def del_item(self, part):
        if part in self.__parts:
            del self.__parts[self.__parts.index(part)]

class Room:
    def __init__(self, furniture):
        self.__furniture = furniture

    def __str__(self):
        return f"У кімнаті {self.__furniture}"

furniture = Furniture()
room = Room(furniture)
print(room)
furniture.add_item("chair")
print(room)
furniture.add_item("sofa")
furniture.add_item("table")
print(room)
furniture.del_item("chair")
print(room)
del room
print(furniture)
