class Student:
    def __init__(self, name, roll_no, m1, m2, m3):
        self.name = name
        self.roll_no = roll_no
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
    def calculate_total(self):
        total = self.m1 + self.m2 + self.m3
        return total
    def calculate_average(self):
        return (self.m1 + self.m2 + self.m3) / 3
    def display_result(self):
        print("Student Name: ", self.name)
        print("Roll Number: ", self.roll_no)
        print("Total Marks: ", self.calculate_total())
        print("Average: ", round(self.calculate_average(), 2))
        if self.m1 >= 35 and self.m2 >= 35 and self.m3 >= 35:
            print("Result: PASS")
        else:
            print("Fail")
s1 = Student("Tushar", 48, 90, 95, 98)
s1.display_result()