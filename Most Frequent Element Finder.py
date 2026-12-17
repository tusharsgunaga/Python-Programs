numbers = [4, 2, 4, 3, 2, 4, 5, 2, 2]
d = {}

for i in numbers:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

max = 0
for key, value in d.items():
    if value > max:
        max = value
        result = key

print(result)