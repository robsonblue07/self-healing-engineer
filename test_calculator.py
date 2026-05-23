# test_calculator.py
from calculator import add_numbers

def test_add_numbers():
    # 5 + 7 should be 12. 
    # With the bug (5 - 7), it will return -2 and fail the test.
    assert add_numbers(5, 7) == 12
    assert add_numbers(0, 0) == 0
    assert add_numbers(-1, 1) == 0