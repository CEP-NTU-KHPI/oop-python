from person import Person, JsonPersonDataEncoder
from json_processor import JsonProcessor


if __name__ == "__main__":

    member_list = []
    for name in ["ivan", "anton", "sergey", "petro", "vasyl"]:
        member_list.append(Person(name, name))

    for member in member_list:
        print(member)

    jp = JsonProcessor(json_file_name="list_data.json",
                       json_encoder=JsonPersonDataEncoder)
    jp.dump(member_list)

    data = jp.load()
    print(data)
