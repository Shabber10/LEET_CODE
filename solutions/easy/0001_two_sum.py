"""1. Two Sum (Easy)"""


def two_sum(nums: list[int], target: int) -> list[int]:
    """
    Return indices of two numbers whose sum equals target.
    Time Complexity: O(n) average
    Space Complexity: O(n)
    """
    seen: dict[int, int] = {}
    for idx, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], idx]
        seen[num] = idx
    return []
