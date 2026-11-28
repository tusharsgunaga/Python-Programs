def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def calculate(callback, operation):
    result = callback(20,10)
    print(operation, "Result: ", result)
calculate(add, "Addition")
calculate(subtract, "Subtraction")