l1 = [1,2,3,4,5,6]
l2 = [3,4,5,6,7,8]
common = []
for i in l1:
    if i in l2:
        common.append(i)
print(common)