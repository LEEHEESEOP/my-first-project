from calculator import add, subtract, multiply, divide
import pytest

def test_add():
    assert add(10, 5) == 15
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_subtract():
    assert subtract(10, 5) == 5
    assert subtract(0, 5) == -5
    assert subtract(-3, -3) == 0

def test_multiply():
    assert multiply(10, 5) == 50
    assert multiply(-2, 3) == -6
    assert multiply(0, 100) == 0

def test_divide():
    assert divide(10, 5) == 2.0
    assert divide(7, 2) == 3.5
    assert divide(-9, 3) == -3.0

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)

def test_divide_by_zero_message():
    with pytest.raises(ValueError, match="0으로 나눌 수 없습니다."):
        divide(5, 0)
