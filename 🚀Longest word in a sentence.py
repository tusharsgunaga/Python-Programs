s = "Python programming develops logical thinking skills"
long = ""
max = 0
for i in s.split():
    count = 0
    for j in i:
        count += 1

    if count > max:
        max = count
        long = i
print(long)