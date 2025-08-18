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

def test_sqrt_approx():
    assert 1.414 <= sqrt_approx(2) <= 1.415  # √2 ≈ 1.414
    assert 3.0 <= sqrt_approx(9) <= 3.001

def test_exp_approx():
    assert 2.718 <= exp_approx(1) <= 2.719  # e^1 ≈ 2.718
    assert 1.0 == exp_approx(0)