from hooks import MetaClass

class User(metaclass=MetaClass):
    def __init__(self, name):
        self.name = name

if __name__ == "__main__":
    print(40*"x")
    print(MetaClass)
    print(40*"=")
    print(User)
    print(40*"*")
    user = User(name="NewUser")
