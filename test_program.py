def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

def test_even():
    assert is_even(4) == True
def test_odd():
    assert is_even(5) == False