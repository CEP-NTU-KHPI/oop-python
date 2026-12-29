class Display:
    def __init__(self):
        self.__state = "Off"

    def on(self):
        self.__state = "On"

    def off(self):
        self.__state = "Off"

    def state(self):
        return self.__class__.__name__ + " is " + self.__state

    def __del__(self):
        print(self.__class__.__name__ + " will be deleted.")



class Keyboard(Display):
    pass

class MotherBoard(Display):
    pass

class FingerScanner(Display):
    pass

class HardDrive(Display):
    pass

class Laptop:
    def __init__(self):
        # далі створюються відповідні об’єкти
        self.__display = Display()
        self.__keyboard = Keyboard()
        self.__motherboard = MotherBoard()
        self.__finger_scanner = FingerScanner()
        self.__hard_drive = HardDrive()
        self.__state = "Off"

    def on(self):
        self.__display.on()
        self.__keyboard.on()
        self.__motherboard.on()
        self.__finger_scanner.on()
        self.__hard_drive.on()
        self.__state = "On"

    def off(self):
        self.__display.off()
        self.__keyboard.off()
        self.__motherboard.off()
        self.__finger_scanner.off()
        self.__hard_drive.off()
        self.__state = "Off"

    def state(self):
        dis_state = f"{self.__display.state()}.\n"
        kb_state = f"{self.__keyboard.state()}.\n"
        mb_state = f"{self.__motherboard.state()}.\n"
        fs_state = f"{self.__finger_scanner.state()}.\n"
        hdd_state = f"{self.__hard_drive.state()}.\n"
        laptop_state = self.__class__.__name__ + " is " + self.__state
        return dis_state + kb_state + mb_state + fs_state +\
           hdd_state + laptop_state

    def __del__(self):
        print(self.__class__.__name__ + " will be deleted.")
