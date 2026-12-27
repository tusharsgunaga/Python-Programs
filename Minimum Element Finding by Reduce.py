from functools import reduce
l = [12,23,34,45,56,67,78,89,90]
min = reduce(lambda x, y: x if x < y else y, l)
print("Minimum Element: ", min)