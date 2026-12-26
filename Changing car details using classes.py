class Car:
    make = "TATA"
    def __init__(self, name, mileage):
        self.name = name
        self.mileage = mileage
c1 = Car("Harrier", 18)
c2 = Car("Nexon", 25)
print(c1.name, c1.mileage, c1.make)
c2.name = "i20"
c2.make = "Hyundai"
print(c2.name, c2.mileage, c2.make)