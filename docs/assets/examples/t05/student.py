class Person():
    def __init__(self, name: str, rate: list):
        self._name = name
        self._rate = rate

    def __str__(self):
        return f'[Person: {self._name}, {self.rate()}]'

    def first_name(self):
        return self._name.split()[0]

    def last_name(self):
        return self._name.split()[1]

    def rate(self):
        return sum(self._rate) / len(self._rate)

class Student():
    def __init__(self, name: str, ranks: list):
        self.person = Person(name, ranks)

    def convert(self, val: int):
        rates = {
            'FX': range(0, 35), 'F': range(35, 60),
            'E': range(60, 65), 'D': range(65, 75),
            'C': range(75, 80), 'B': range(80, 90),
            'A': range(90, 101)
        }
        return next((k for k, v in rates.items() if val in v), None)

    def rate(self):
        # делегування обчислення рейтингу
        return self.convert(int(self.person.rate()))

    def __getattr__(self, attr: str):
        #  делегування інших методів, які відсутні у власному класі
        return getattr(self.person, attr)

    def __str__(self):
        return str(self.person)

if __name__ == '__main__':
    student = Student('Petro Petrenko', [65, 80, 75, 72, 98])
    print(f"{student.last_name()} {student.first_name()}: {student.rate()}")
