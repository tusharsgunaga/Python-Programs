from functools import reduce
n = ("cat elephant dog fish hippopotamus")
avg = 0
s = n.split()
for i in s:
    avg += len(i) / 5

result = list(filter(lambda x: x if len(x) > avg else None, s))

total = reduce(lambda x, y: x if len(x) > len(y) else y, result)
print(total)