str = input("Enter the string: ")
d = {}
for i in str.lower():
    if i != " ":
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
for key, value in d.items():
    if value > 1:
        print(key, ":", value)