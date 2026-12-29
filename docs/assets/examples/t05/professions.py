class Teacher:

    def teach(self):
        print("Я навчаю.")

    def run(self):
        print("Я біжу.")

    def walk(self):
        print("Я йду.")

class Doctor:

    def treat(self):
        print("Я лікую.")

    def run(self):
        print("Я біжу.")

    def walk(self):
        print("Я йду.")

if __name__ == "__main__":
    teacher = Teacher()
    doctor = Doctor()
    teacher.teach()
    doctor.treat()
