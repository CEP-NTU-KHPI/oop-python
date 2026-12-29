class Computer:
    def __init__(self):
        self.__state = "Off"

    def on(self):
        self.__state = "On"

    def off(self):
        self.__state = "Off"

    def state(self):
        return f"{type(self).__name__} is '{self.__state}'."

class Display(Computer):
    pass

class Keyboard(Computer):
    pass

class Printer(Computer):
    pass

class Scanner(Computer):
    pass

class Workstation:
    def __init__(self, computer, display, keyboard, printer, scanner, seat_id):
        self.__computer = computer
        self.__display = display
        self.__keyboard = keyboard
        self.__printer = printer
        self.__scanner = scanner
        self.__seat_id = seat_id
        self.__state = "Off"

    def on(self):
        self.__computer.on()
        self.__display.on()
        self.__keyboard.on()
        self.__printer.on()
        self.__scanner.on()
        self.__state = "On"

    def off(self):
        self.__computer.off()
        self.__display.off()
        self.__keyboard.off()
        self.__printer.off()
        self.__scanner.off()
        self.__state = "Off"

    def state(self):
        return self.__class__.__name__ +  " is "+ self.__state

    def __del__(self):
        self.off()
        print(self.__class__.__name__ + " will be deleted.")
