#include "roles.hpp"
// Очікуємо помилку через неоднозначний виклик run().
int main() {
    Professor professor = Professor();
    Lecturer lecturer = Lecturer();
    professor.run();
    lecturer.run();
    }
