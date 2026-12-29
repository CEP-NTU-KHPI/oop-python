"""Каталог клієнтів. Кожному номеру відповідає один запис."""

class RecordData:

    def __init__(self, a, b):
        self.a = a
        self.b = b


class Address:

    def __init__(self, city, street, num) -> None:
        self.city = city
        self.street = street
        self.num = num


class Person:
    def __init__(self, name, surname, age) -> None:
        self.name = name
        self.surname = surname
        self.age = age


class Client:
    def __init__(self, person: Person, address: Address, is_vip=False) -> None:
        self.person = person
        self.is_vip = is_vip
        self.address = address


class Record:
    def __init__(self, client: Client, data: RecordData) -> None:
        self.client = client
        self.data = data


    def __str__(self):
        person = self.client.person
        return f"{person.name} {person.surname}: {self.data.a}, {self.data.b}"


class Catalog:
    def __init__(self):
        self.records = {}

    def add(self, key, record: Record):
        self.records[key] = record

    def print(self):
        for key, record in self.records.items():
            print(f"id: {key}, {record}")


if __name__ == "__main__":
    address = Address(city="Kharkiv", street="Ya. Mudroho", num=25)
    person = Person(name="Roman", surname="Ivanov", age=19)
    client = Client(person, address, is_vip=True)
    catalog = Catalog()
    for key, value in enumerate([7, 8, 9], start=1):
        catalog.add(key, Record(client, RecordData(5, value)))
    catalog.print()
