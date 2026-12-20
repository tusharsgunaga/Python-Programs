l = [4, 2, 5, 4, 3, 2, 6, 5, 5]
d = []
seen = []
for i in l:
    if i in seen:
        if i not in d:
            d.append(i)
    else:
        seen.append(i)
print(seen)