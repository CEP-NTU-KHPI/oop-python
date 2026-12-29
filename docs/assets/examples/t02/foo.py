from typing import Any

states = str

class Foo:
    # атрибути
    name : str
    __id : int
    _state : states
    all : Any
    # методи
    def move(self) -> None: ...
    def __fix_id(self, id: int) -> bool: ...
    def _state(self) -> states: ...
    def all(self) -> Any: ...
