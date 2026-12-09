n = int(input("Enter the number of rows: "))
for i in range(n, 0, -1):
    for j in range(i, n + 1):
        print(j, end=" ")
    print()