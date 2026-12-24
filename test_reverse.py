def reverse_string(s):
    return str(s)[::-1]
def test_check1():
    assert reverse_string("12345") == "54321"
def test_check2():
    assert reverse_string("hello") == "olleh"
