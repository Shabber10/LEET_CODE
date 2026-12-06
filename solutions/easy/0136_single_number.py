"""136. Single Number (Easy)"""


def single_number(nums: list[int]) -> int:
    """
    Find the unique element where every other element appears twice.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    ans = 0
    for num in nums:
        ans ^= num
    return ans
