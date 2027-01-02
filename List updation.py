list1 = [ 'Karnataka', 'Tamilnadu', 'Kerala', 'Andhra', 'Telangana', 'Goa']
result1 = list(map(lambda x: x.upper(), filter(lambda x: len(x) < 4, list1)))
result2 = list(filter(lambda x: "r" in x, list1))
print("New List1: ", result1)
print("New List2: ", result2)