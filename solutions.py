"""Короткие реализации для блока Python тестового задания StackBridge."""

from __future__ import annotations


def is_isomorphic(left: str, right: str) -> bool:
    """Return whether two strings have a one-to-one character mapping."""
    if len(left) != len(right):
        return False

    left_to_right: dict[str, str] = {}
    right_to_left: dict[str, str] = {}
    for left_char, right_char in zip(left, right):
        if left_to_right.get(left_char, right_char) != right_char:
            return False
        if right_to_left.get(right_char, left_char) != left_char:
            return False
        left_to_right[left_char] = right_char
        right_to_left[right_char] = left_char
    return True


def missing_number(numbers: list[int]) -> int:
    """Return the missing number from a shuffled sequence 1..n with one gap."""
    upper_bound = len(numbers) + 1
    return upper_bound * (upper_bound + 1) // 2 - sum(numbers)


def prime_factors(number: int) -> list[int]:
    """Return prime factors of a positive integer in non-decreasing order."""
    if number < 2:
        return []

    factors: list[int] = []
    divisor = 2
    remainder = number
    while divisor * divisor <= remainder:
        while remainder % divisor == 0:
            factors.append(divisor)
            remainder //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if remainder > 1:
        factors.append(remainder)
    return factors
