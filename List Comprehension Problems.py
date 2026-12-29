list1 = [10,34,32,21,370,101]
l1 = [i for i in list1 if i % 2 == 0]
l2 = [(i, i ** 0.5) for i in list1]
print(l1)
print(l2)