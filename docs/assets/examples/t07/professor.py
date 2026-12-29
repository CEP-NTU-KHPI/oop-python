class Person():
    def run(self):
        print("I can run.")

class Employee():
    def work(self):
        print("I can work.")

class Professor(Person, Employee):
    def research(self):
        print("I can research.")

if __name__ == '__main__':
    professor = Professor()
    professor.run()
    professor.work()
    professor.research()
