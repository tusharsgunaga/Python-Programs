from functools import reduce
n = [1,2,3,4,5]
result = list(filter(lambda x: x if x % 2 == 0 else 0, n))
sum = reduce(lambda s,t: s + t, result)
prod = reduce(lambda s,t: s*t, result)
print("The sum of the even numbers are: ", sum)
print("The product of even numbers are: ", prod)