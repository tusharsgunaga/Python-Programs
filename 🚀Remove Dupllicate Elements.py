n = [4, 2, 4, 3, 2, 5, 3, 6]
unique = []
for i in n:
    if i not in unique:
        unique.append(i)

print(unique)