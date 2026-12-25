import numpy as np
marks = np.array([45, 78, 88, 62, 90, 55, 70, 84])
marks_matrix = marks.reshape(2, 4)
mask = marks_matrix >= 75
highest_marks = marks_matrix[mask]
print("Reshaped Matrix: ", marks_matrix)
print("Boolean Mask: ", mask)
print("Highest Marks: ", highest_marks)