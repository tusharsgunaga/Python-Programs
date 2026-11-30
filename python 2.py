n = int(input("Enter total elements in the list: "))
A = []
B = []
for i in range(n):
    x = int(input("Enter the number for A: "))
    A.append(x)
    y = int(input("Enter the number for B: "))
    B.append(y)
s = list(zip(A, B))
print(s)
maxi = max(s, key= lambda a: a[0] + a[1])
mini = min(s, key= lambda a: a[0] + a[1])
print(maxi)
print(mini)