l1 = [1,2,3,4,5]
l2 = [2.4,0.31,5]
common = []
for i in l1:
    if i in l2:
        common.append(i)
print("The common elements: ", common)