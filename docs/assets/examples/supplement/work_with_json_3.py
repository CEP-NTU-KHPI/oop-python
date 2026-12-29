import json

from my_list_container import MyListContainer, JsonHelper
from json_processor import JsonProcessor


if __name__ == "__main__":
    jp = JsonProcessor("test_container.json", JsonHelper)
    mc = MyListContainer([1, 2, 3, 4, 5, 6])
    jp.dump(mc)
