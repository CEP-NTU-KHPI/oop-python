class Person:

    def run(self):
        print("Я біжу.")

    def walk(self):
        print("Я йду.")

class Teacher(Person):

    def teach(self):
        print("Я навчаю.")

class Doctor(Person):

    def treat(self):
        print("Я лікую.")

if __name__ == "__main__":
    teacher = Teacher()
    doctor = Doctor()
    doctor.run()
    doctor.walk()
    teacher.run()
    teacher.walk()
