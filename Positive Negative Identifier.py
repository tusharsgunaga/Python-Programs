l = [1,-2,3,-4,5,-6]
positive = []
negative = []
for i in l:
    if i > 0:
        positive.append(i)
    else:
        negative.append(i)
print("The Positive Numbers: ", positive)
print("The Negative Numbers: ", negative)