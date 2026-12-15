str = "programming"
d = {}
for i in str:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
highest = 0
for value in d.values():
    if value > highest:
        highest = value
second_highest = 0
for value in d.values():
    if value < highest and value > second_highest:
        second_highest = value
for key, value in d.items():
    if value == second_highest:
        print(key)
        break