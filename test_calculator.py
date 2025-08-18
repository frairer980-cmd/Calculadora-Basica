# test_calculator.py
from calculator import add, subtract

def test_add():
    assert add(3, 2) == 5
    assert add(-1, -1) == -2

def test_subtract():
    assert subtract(10, 5) == 5

def test_multiply():
    assert multiply(3, 4) == 12

def test_divide():
    assert divide(10, 2) == 5.0
    with pytest.raises(ValueError):
        divide(5, 0)