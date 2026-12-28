import pytest
from tools.calculator import calculate


def test_addition():
    assert calculate("250 + 350") == 600


def test_subtraction():
    assert calculate("500 - 200") == 300


def test_multiplication():
    assert calculate("25 * 4") == 100


def test_division():
    assert calculate("100 / 5") == 20


def test_decimal_calculation():
    assert calculate("10.5 + 2.5") == 13


def test_negative_numbers():
    assert calculate("-10 + 5") == -5


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculate("10 / 0")


def test_invalid_expression():
    with pytest.raises(ValueError):
        calculate("10 + abc")