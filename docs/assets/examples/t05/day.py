class Person:

    def wake_up(self):
        print(f"{self} is waking up.")

    def walk(self):
        print(f"{self} is walking.")

    def sleep(self):
        print(f"{self} is sleeping.")

    def work_day(self):
        self.wake_up()
        self.walk()
        if hasattr(self, "study"): self.study()
        self.sleep()

    def __str__(self):
        return f"{self.__class__.__name__}"

class Student(Person):

    def study(self):
        print(f"{self} is studying.")

    def sleep(self):
        print(f"{self} is preparing for exams.")

if __name__ == "__main__":
    person = Person()
    student = Student()
    person.work_day()
    print("="*30)
    student.work_day()
