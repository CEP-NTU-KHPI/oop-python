class Door:
    colour = 'brown'

    def __init__(self, number, status):
        self.number = number
        self.status = status

    @classmethod
    def knock(cls):
        print("Knock!")

    @classmethod
    def paint(cls, colour):
        cls.colour = colour

    def open(self):
        self.status = 'open'

    def close(self):
        self.status = 'closed'

class SecurityDoorInheritance(Door):
    colour = 'gray'
    locked = True

    def open(self):
        if self.locked:
            return
        super().open()


class SecurityDoorComposition:
    locked = True

    def __init__(self, number, status):
        self.door = Door(number, status)

    def open(self):
        if self.locked:
            return
        self.door.open()

    def __getattr__(self, attr):
        return getattr(self.door, attr)


class ComposedDoor:
    def __init__(self, number, status):
        self.door = Door(number, status)

    def __getattr__(self, attr):
        return getattr(self.door, attr)


if __name__ == "__main__":
    for door_class in (SecurityDoorInheritance, SecurityDoorComposition):
        door = door_class(345, "closed")
        door.open()
        print(door.status)
        door.locked = False
        door.open()
        print(door.status)
