class X:
    def __init__(self, list1, list2):
        self.list1 = list1
        self.list2 = list2
class Y(X):
    def display(self):
        result = self.list1 + self.list2
        print(result)
obj = Y([10, 20, 30], [40, 50, 60])
obj.display()