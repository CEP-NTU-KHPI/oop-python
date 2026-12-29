import json


class Person:
    """
    Визначаємо клас користувача
    """

    def __init__(self, name, surname):
        self.__name = name
        self.__surname = surname

    def __str__(self) -> str:
        return f"{self.info()}"

    def info(self):
        return f"Person : {self.__name} {self.__surname}"

    def fields(self):
        return {"name": self.__name, "surname": self.__surname}


class JsonPersonDataEncoder(json.JSONEncoder):
    def default(self, data):
        if isinstance(data, Person):
            return data.fields()
        return super().default(data)
