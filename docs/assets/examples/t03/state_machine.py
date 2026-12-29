from enum import Enum

class State(Enum):
    '''Перелік, що описує допустимі стани'''
    OFF = 0
    ON = 1
    INITIAL = 2
    OPERATE = 3
    ERROR = 4


class StateMachine:
    '''Клас машини станів'''
    def __init__(self) -> None:
        self.__state = State.OFF

    def on(self):
        if self.__state == State.OFF:
            self.__state = State.ON
        else:
            self.__state = State.ERROR

    def operate(self):
        if self.__state == State.INITIAL:
            self.__state = State.OPERATE
        else:
            self.__state = State.ERROR

    def init(self):
        if self.__state == State.ON:
            self.__state = State.INITIAL
        else:
            self.__state = State.ERROR

    def off(self):
        if self.__state != State.OFF:
            self.__state = State.OFF

    @property
    def state(self):
        return self.__state
