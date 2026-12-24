class MyDate:
    def __init__(self, d, m, y):
        self.dd = d
        self.mm = m
        self.yy = y
    def __str__(self):
        return str(self.dd) + "-" + str(self.mm) + "-" + str(self.yy)
a = MyDate(19, 9, 2008)
print(a)