l = [2, 3, 2, 5, 3, 2, 6, 5, 5, 7]
repeat = {}
for i in l:
    if i not in repeat:
        repeat[i] = 1
    else:
        repeat[i] += 1
for key, value in repeat.items():
    if value > 1:
        print(key, ":",value)