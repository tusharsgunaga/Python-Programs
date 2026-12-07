def calculate_total(m1, m2, m3):
    return m1 + m2 + m3
def calculate_average(total):
    return (total) / 3
def find_grade(avg):
    if avg >= 90:
        return 'A'
    elif avg >= 75:
        return 'B'
    elif avg >= 60:
        return 'C'
    else:
        return 'D'