#!/usr/bin/python3
"""
A function that copies and pastes a x-ter
to occur n times or below but not above
"""


def minOperations(n):
    """Calculations of operations to get

    Args:
        n (int): The target number of set characters.

    Returns:
        int: The minimum number of operations required
    """

    if n <= 1:
        return 0

    operations = 0
    i = 2
    while i <= n:
        if n % i == 0:
            operations += i
            n //= i
        else:
            i += 1

    return operations
