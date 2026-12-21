def digit(n):
    if n == 0:
        return 0
    elif (n % 10) % 2 == 0:
        return n % 10 + digit(n // 10)
    else:
        return digit(n // 10)
print(digit(583624))