class Engine:
    def __init__(self, _type):
        self.__type = _type

    def get_type(self):
        return f"Двигун: {self.__type}"

class Fuselage:
    def __init__(self, _type, num_of_seats):
        self.__type = _type
        self.__seats = num_of_seats

    def get_type(self):
        return f"Фюзеляж: {self.__type} має {self.__seats} місць.\n"
class Wing:
    def __init__(self, _type, with_winglets):
        self.__type = _type
        self.__winglets = with_winglets

    def get_type(self):
        return f"Крило: {self.__type} із вінглетами {self.__winglets}.\n"


class Chassis:
    def __init__(self, num_of_wheels):
        self.__num_of_wheels = num_of_wheels

    def get_type(self):
        return f"Шасі складається із {self.__num_of_wheels} коліс.\n"


class TailPlane:
    def __init__(self, _type):
        self.__type = _type

    def get_type(self):
        return f"Кіль {self.__type}.\n"


class AircraftFamily:
    def __init__(self, family, model, generation):
        self.__family = family
        self.__model = model
        self.__generation = generation

    def get_type(self):
        return f"{self.__family} {self.__model}-{self.__generation} "


class Airplane:
    type : str
    def __init__(self, model: AircraftFamily, engine: Engine, num_of_engines: int, wing: Wing):
        self.__model = model
        self.__engine = engine
        self.__num_of_engines = num_of_engines
        self.__wing = wing
        self.__chassis = Chassis(4)
        self.__tail = TailPlane("Custom")
        self.__fuselage = Fuselage("narrow-body", 160)

    def get_type(self):
        out = f"{self.__model.get_type()}:\n" + \
            self.__engine.get_type() + f" у кількості {self.__num_of_engines} штук.\n" + \
            self.__fuselage.get_type() + \
            self.__wing.get_type() + \
            self.__chassis.get_type() + \
            self.__tail.get_type() + \
            f"Тип літака {Airplane.type}"
        return out

    @classmethod
    def airplane_type(cls):
        return cls.type


if __name__ == "__main__":
    Airplane.type = "Jet"
    plane = Airplane(AircraftFamily("Airbus", "320", "200"), Engine("P&W-650A"), 2, Wing("Composite", False))
    print(plane.get_type())
    Airplane.type = "Propeller"
    print(plane.get_type())
