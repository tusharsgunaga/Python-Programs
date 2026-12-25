students = [("S101", 35), ("S102", 42), ("S103", 48), ("S104", 55), ("S105", 60)]
passed  = filter(lambda s: s[-1] >= 40, students)
updated = map(lambda s: (s[0], s[1] + 10) if s[1] > 50 else (s[0], s[1] + 5), passed)
print(list(updated))