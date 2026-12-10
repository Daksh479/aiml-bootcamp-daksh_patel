"""Small math helpers: average, biggest value, and prime checking."""


def average(nums: list[int]) -> float:
    """Return the arithmetic mean of a list of numbers.

    Args:
        nums: The numbers to average.

    Returns:
        The sum of the numbers divided by how many there are.

    Raises:
        ValueError: If nums is empty, because the mean is undefined.
    """
    if not nums:
        raise ValueError("cannot average an empty list")
    return sum(nums) / len(nums)


def biggest(nums: list[int]) -> int:
    """Return the largest number in a list.

    Args:
        nums: The numbers to search. Negative numbers are allowed.

    Returns:
        The largest value. For a single-element list, that element
        is returned.

    Raises:
        ValueError: If nums is empty, because there is no largest value.
    """
    if not nums:
        raise ValueError("cannot find the biggest of an empty list")
    result = nums[0]
    for n in nums:
        if n > result:
            result = n
    return result


def is_prime(n: int) -> bool:
    """Return True if n is a prime number, otherwise False.

    Args:
        n: The number to check.

    Returns:
        True if n is prime. False for 0, 1, and all negative numbers,
        since primes must be 2 or greater.
    """
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True