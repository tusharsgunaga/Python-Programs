import pytest
def divide(a, b):
    return a / b
def test_divide():
    with pytest.raises(ZeroDivisionError):
        divide(10,0) == 5