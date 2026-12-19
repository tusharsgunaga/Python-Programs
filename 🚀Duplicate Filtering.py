l = [4, 2, 5, 4, 3, 2, 6, 5, 5]

def dupli():
    seen = set()
    repeated = set()

    for i in l:
        if i in seen and i not in repeated:
            yield i
            repeated.add(i)
        else:
            seen.add(i)

print(list(dupli()))