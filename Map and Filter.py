l = [2, 3, 6, 8, 9, 12, 15, 17]
res = list(filter(lambda x: x % 3 == 0, l))
a = list(map(lambda x: x ** 2, res))
print(a)