l = [1,2,2,3,3,5,6,4,3,5]
d = {}
for i in l:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
print(d)