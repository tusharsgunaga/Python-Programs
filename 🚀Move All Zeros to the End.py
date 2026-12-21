l = [0, 5, 0, 3, 8, 0, 2]
z = []
zero = []
for i in l:
    if i == 0:
        zero.append(i)
    else:
        z.append(i)
print(z + zero)