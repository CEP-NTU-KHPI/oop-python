class Foo:
    class_variable = 1

    @classmethod
    def show(cls):
        print("@classmethod receives the class:")

        print (f"{cls.__name__}: {cls.class_variable}")

    @staticmethod
    def help():
        print("@staticmethod refers explicitly to Foo:")

        print (f"{Foo.__name__}: {Foo.class_variable}")

class Bar(Foo): pass

if __name__ == "__main__":
    b = Bar()
    b.show()
    b.help()
