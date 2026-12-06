def flatten(data):
    result = []
    for i in data:
        if isinstance(i, list):
            result.extend(flatten(i))
        else:
            result.append(i)
    return result
data = [1, [2, 3], [4, [5, 6]], 7]
print(flatten(data))