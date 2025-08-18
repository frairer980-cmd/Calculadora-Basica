# test_calculator.py
from calculator import add, subtract

def test_add():
    assert add(3, 2) == 5
    assert add(-1, -1) == -2

def test_subtract():
    assert subtract(10, 5) == 5