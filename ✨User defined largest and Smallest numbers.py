def numbers(l):
    maxi = l[0]
    mini = l[0] 
    for i in l:
        if i > maxi:
            maxi = i
        else:
            mini = i
    return maxi, mini
l = [12,45,6,78,23,9,56,34,89,15]
maxi, mini = numbers(l)
print("Max: ", maxi)
print("Min: ", mini)