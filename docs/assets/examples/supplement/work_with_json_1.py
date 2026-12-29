from person import Person, JsonPersonDataEncoder
from json_processor import JsonProcessor

# test data
DATA = {
    "vcard": {
        "name": "Petro",
        "surname": "Petrenko"
    }
}

if __name__ == "__main__":
    #--- тест
    test_jp = JsonProcessor()
    test_jp.dump(DATA)
    print(test_jp.load())

    #--- робота з класом
    jp = JsonProcessor(json_file_name="person.json",
                       json_encoder=JsonPersonDataEncoder)
    john = Person("John", "Doe")
    print(john)
    jp.dump(john)

    #--- результат
    data = jp.load()
    jane = Person("Jane", data["surname"])
    print(jane)
