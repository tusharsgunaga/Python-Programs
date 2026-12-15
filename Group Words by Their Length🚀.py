words = ["apple", "bat", "cat", "mango", "dog", "kiwi"]
d = {}
for i in words:
    length = len(i)

    if length in d:
        d[length].append(i)
    else:
        d[length] = [i]
print(d)