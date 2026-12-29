class Person():
    def run(self):
        print("Person says 'I can run.'")

class Employee():
    def run(self):
        print("Employee says 'I can't run.'")

class Professor(Person, Employee):
    def research(self):
        print("I can research.")

class Lecturer(Employee, Person):
    def lecture(self):
        print("I can lecture.")

if __name__=='__main__':
    professor = Professor()
    professor.run()
    lecturer = Lecturer()
    lecturer.run()
