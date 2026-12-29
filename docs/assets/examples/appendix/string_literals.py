"""Приклади з таблиць Г.1 і Г.2. Запуск із перевірками через assert."""
from types import SimpleNamespace

plain = 'два\nрядки'
raw = r'два\nрядки'
text = u'рядок'
word = 'так'
repeated = f'{word * 3}'
data = 'рядок'.encode('utf-8')
file_name = 'data'
path = rf'home\my_doc\{file_name}.csv'
raw_bytes = br'\x77\x6f\x72\x6c\x64'

assert plain.splitlines() == ['два', 'рядки']
assert raw == 'два\\nрядки'
assert isinstance(text, str) and repeated == 'тактактак'
assert isinstance(data, bytes) and data.decode() == text
assert path == r'home\my_doc\data.csv'
assert raw_bytes != b'world' and raw_bytes.startswith(b'\\x77')

name = 'Python'
obj = SimpleNamespace(weight=5)
players = ['Ada', 'Lin']
assert "First, count to {0}".format(3) == 'First, count to 3'
assert "Bring me a {}".format("book") == 'Bring me a book'
assert "From {} to {}".format(1, 5) == 'From 1 to 5'
assert f"My quest is {name}" == 'My quest is Python'
assert f"Weight in tons {obj.weight}" == 'Weight in tons 5'
assert f"Destroyed: {players[0]}" == 'Destroyed: Ada'
