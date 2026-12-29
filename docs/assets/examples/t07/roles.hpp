#include <iostream>
struct Person {
    virtual void run() {
        std::cout << "Person says \"I can run.\"" << std::endl;
    }
};
struct Employee {
    virtual void run() {
        std::cout << "Employee says \"I can work.\"" << std::endl;
    }
};
struct Professor : public Person, public Employee {
    void research() {
        std::cout << "I can research." << std::endl;
    }
};
struct Lecturer : public Employee, public Person {
    void lecture() {
        std::cout << "I can lecture." << std::endl;
    }
};
