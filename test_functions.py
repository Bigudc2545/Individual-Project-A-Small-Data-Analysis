
from functions import calculate_mean, calculate_difference


def test_calculate_mean():
    assert calculate_mean([10, 20, 30]) == 20


def test_calculate_mean_single_value():
    assert calculate_mean([5]) == 5


def test_calculate_mean_negative_values():
    assert calculate_mean([-10, 0, 10]) == 0


def test_calculate_difference():
    assert calculate_difference(10, 4) == 6


def test_calculate_difference_negative():
    assert calculate_difference(4, 10) == -6


def test_calculate_difference_equal():
    assert calculate_difference(5, 5) == 0
