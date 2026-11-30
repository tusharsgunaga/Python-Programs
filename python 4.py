x = [1,4,2]
y = [1,4,2]
n = list(zip(x,y))
distance1 = max(n, key= lambda a: (a[0] ** 2 + a[1] ** 2)*1/2)
print(distance1)
distance2 = min(n, key= lambda a: (a[0] ** 2 + a[1] ** 2)*1/2)
print(distance2)