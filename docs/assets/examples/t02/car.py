class Car(object):
    def __init__(self, ctype='Car'):
        self.car_type = ctype

    @classmethod
    def Sport(cls):
        return cls('Sport')

if __name__ == "__main__":
    c = Car()
    v = Car.Sport()
    print(type(c))
    print(type(v))
    print(c.car_type)
    print(v.car_type)
