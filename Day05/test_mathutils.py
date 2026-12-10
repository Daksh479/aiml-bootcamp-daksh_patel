import pytest
from mathutils import average, biggest, is_prime


# ---------- average ----------
def test_average_normal():
    assert average([2, 4, 6]) == 4

def test_average_single_element():
    assert average([7]) == 7

def test_average_negative_numbers():
    assert average([-2, -4]) == -3

def test_average_empty_list_raises():
    with pytest.raises(ValueError):
        average([])


# ---------- biggest ----------
def test_biggest_normal():
    assert biggest([3, 9, 2]) == 9

def test_biggest_single_element():
    assert biggest([5]) == 5

def test_biggest_all_negative():
    assert biggest([-5, -2, -9]) == -2

def test_biggest_empty_list_raises():
    with pytest.raises(ValueError):
        biggest([])


# ---------- is_prime ----------
def test_is_prime_true_for_primes():
    assert is_prime(2) is True
    assert is_prime(13) is True

def test_is_prime_false_for_composites():
    assert is_prime(4) is False
    assert is_prime(15) is False

def test_is_prime_zero_and_one():
    assert is_prime(0) is False
    assert is_prime(1) is False

def test_is_prime_negative():
    assert is_prime(-7) is False
