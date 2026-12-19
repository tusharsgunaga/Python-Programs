def oddpal():
    for x in range(10, 201):
        if x % 2 != 0 and str(x) == str(x)[::-1]:
            yield x
print(list(oddpal()))