e = [
    ("Ramesh", 25000),
    ("Suresh", 45000),
    ("Mahesh", 38000),
    ("Ganesh", 55000)
]
maxi = max(e, key= lambda x: x[1])
print(maxi)