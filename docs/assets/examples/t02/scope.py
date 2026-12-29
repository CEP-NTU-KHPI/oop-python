MODULE_SCOPE_CONSTANT = 3.14   # модуль
module_scope_variable = 0      # модуль
class A:
    class_scope_variable = 0    # клас (static у C++, Java)
    CLASS_SCOPE_CONSTANT = 2.72 # клас
    def __init__(self):
        self.object_scope_variable = 0 # об'єкт
    
    def do(self, some_parameter):
        local_scope_variable = 0  # метод
