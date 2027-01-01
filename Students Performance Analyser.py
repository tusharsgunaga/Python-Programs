marks = {"Anagha": 85, "Surabhi": 90, "Tejas": 78, "Tushar": 92, "Lennon": 88}
average = sum(marks.values()) / len(marks)
topper = max(marks, key=marks.get)
sorted = sorted(marks.items(), key=lambda x: x[1], reverse=True)
print("Sorted Marks: ", sorted)
print(f"Average Marks: {average:.2f}")
print(f"Topper: {topper} with {marks[topper]} marks")