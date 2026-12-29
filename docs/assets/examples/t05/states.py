class Person():
    def __init__(self, name, birth, id_card, id_code):
        self.__name = name
        self.__birth_date = birth
        self.__id_card = id_card
        self.__id_code = id_code
        self.__states = {
            'walk': "I'm walking",
            'sleep': 'I\'m sleeping',
            'run': 'I\'m running' }
        self.__state = None

    def date_of_birth(self):
        return self.__birth_date

    def name(self):
        return f"My name is {self.__name}"

    def id_card(self):
        return f"Number of ID card is {self.__id_card}"

    def id_code(self):
        return f"ID code is {self.__id_code}"

    def walk(self):
        self.__state = 'walk'

    def sleep(self):
        self.__state = 'sleep'

    def run(self):
        self.__state = 'run'

    def what_do_you_do(self):
        return self.__states[self.__state]

class Student(Person):
    def __init__(self, name, birth, id_card, id_code, group, rating, record_book):
        self.__group = group
        self.__rating = rating
        self.__record_book = record_book
        super().__init__(name, birth, id_card, id_code)
        self.__states = {
            'study': 'I\'m learning Python.'
        }
        self.__state = None

    def study(self):
        self.__state = 'study'

    def what_do_you_do(self):
        return self.__states[self.__state]

class Employee(Person):
    def __init__(self,  name, birth, id_card, id_code, pass_card):
        self.__pass = pass_card
        super().__init__(name, birth, id_card, id_code)
        self.__states = {
            'work': 'I\'m working'
        }
        self.__state = None

    def work(self):
        self.__state = 'work'

    def what_do_you_do(self):
        return self.__states[self.__state]

class Manager(Employee):
    def __init__(self,  name, birth, id_card, id_code, pass_card, department):
        self.__dep =  department
        super().__init__(name, birth, id_card, id_code, pass_card)
        self.__states = {
            'work': 'I\'m managing'
        }
        self.__state = None

    def work(self):
        self.__state = 'work'

    def what_do_you_do(self):
        return self.__states[self.__state]

class Driver(Employee):
    def __init__(self,  name, birth, id_card, id_code, pass_card, category):
        self.__cat =  category
        super().__init__(name, birth, id_card, id_code, pass_card)
        self.__states = {
            'work': 'I\'m driving'
        }
        self.__state = None

    def work(self):
        self.__state = 'work'

    def what_do_you_do(self):
        return self.__states[self.__state]

class Trainee(Employee):
    def __init__(self, name, birth, id_card, id_code, pass_card, position, term):
        self.__pos = position
        self.__term = term
        super().__init__(name, birth, id_card, id_code, pass_card)
        self.__states = {
            'work': 'I\'m training',
            'study': 'I\'m learning Python.'
        }
        self.__state = None

    def work(self):
        self.__state = 'work'

    def study(self):
        self.__state = 'study'

    def what_do_you_do(self):
        return self.__states[self.__state]

manager = Manager('Ivanov', '10/10/2000', 'MK234567', '123456789', '101', 'R&D')
manager.work()
print(manager.what_do_you_do())
manager.run()
# Після run() знову побачимо повідомлення про роботу. Чому?
print(manager.what_do_you_do())
