class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed
    def describe(self):
        return f"{self.brand} can go upto {self.speed} km/h"
class Car(Vehicle):
    def __init__(self, brand, speed, doors):
        super().__init__(brand, speed)
        self.doors = doors
    def describe(self):
        return f"{self.brand} can go upto {self.speed} km/h and there are {self.doors} doors"
a = Car("Tata", 240, 4)
print(a.describe())