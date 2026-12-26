class A:
    def __init__(self, l):
        self.l = l
class B(A):
    def remove_duplicates(self):
        self.l =  list(dict.fromkeys(self.l))
        return self.l
l = [10, 20, 30, 40, 30, 50, 40, 60, 70, 90]
obj = B(l)
print("L: ", obj.remove_duplicates())