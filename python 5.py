def make_multiplier(n):
    def function_name(x):
        return n * x
    return function_name
x = make_multiplier(3)
print(x(10))
