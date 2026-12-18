s = "swiss"
d = {}
for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
print(d)
for key, value in d.items():
    if value == 1:
        print(key)
        break