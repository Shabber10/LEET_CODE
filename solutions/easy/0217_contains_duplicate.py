"""217. Contains Duplicate (Easy)"""


def contains_duplicate(nums: list[int]) -> bool:
    """
    Return True if any value appears at least twice in nums.
    Time Complexity: O(n) average
    Space Complexity: O(n)
    """
    seen: set[int] = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False
