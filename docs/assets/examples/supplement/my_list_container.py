import json


class MyListContainer:
    def __init__(self, data) -> None:
        self.__data = list(data)

    def __len__(self):
        return len(self.__data)

    def __getitem__(self, key):
        return self.__data[key]

    def __setitem__(self, key, value):
        self.__data[key] = value

    def __delitem__(self, key):
        del self.__data[key]

    def __iter__(self):
        return iter(self.__data)

    def append(self, value):
        self.__data.append(value)

    def extend(self, value):
        self.__data.extend(value)

    def __str__(self):
        return f"{self.__data}"

    def data(self):
        return self.__data


class JsonHelper(json.JSONEncoder):
    def default(self, data):
        if isinstance(data, MyListContainer):
            return data.data()
        return super().default(data)
