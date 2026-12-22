def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b

def test_add():
    assert add(5, 3) == 8
def test_sub():
    assert subtract(9, 8) == 1
def test_mult():
    assert multiply(6, 5)