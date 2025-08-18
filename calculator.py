# calculator.py
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("No se puede dividir por cero")
    return a / b

def sqrt_approx(x, iterations=10):
    if x < 0:
        raise ValueError("No se permiten números negativos")
    guess = x / 2.0
    for _ in range(iterations):
        guess = 0.5 * (guess + x / guess)
    return guess



