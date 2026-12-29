import json

# Заготовка класу для роботи із JSON-даними
# задаємо файли та визначаємо всі необхідні конфігурації
# обробляємо винятки й т.п.

# ---------------------
# JSON          Python
# ---------------------
# object        dict
# array         list
# string        str
# number (int)  int
# number (real) float
# true          True
# false         False
# null          None

class JsonProcessor:
    def __init__(self, json_file_name="data.json", json_encoder=None) -> None:
        self.__filename = json_file_name
        self.__encoder = json_encoder

    def load(self):
        """Функція для зчитування файлу
        """
        with open(self.__filename, "r", encoding="utf-8") as data_file:
            data = json.load(data_file)
        return data

    def dump(self, data):
        """Записуємо дані у файл JSON.
        """
        with open(self.__filename, "w", encoding="utf-8") as data_file:
            json.dump(data, data_file, indent=4,
                      sort_keys=True, cls=self.__encoder)

