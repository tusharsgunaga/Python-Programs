def calculator(a,b,operation):
    return operation(a,b)
def add(a,b):
    return a + b
def subtract(a,b):
    return a - b
def multiply(a,b):
    return a * b
def divide(a,b):
    return a / b
print("Addition: ", calculator(10, 5, add))
print("Subtraction: ", calculator(10, 5, subtract))
print("Multiplication: ", calculator(10, 5, multiply))
print("Division: ", calculator(10, 5, divide))