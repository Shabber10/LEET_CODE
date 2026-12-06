"""53. Maximum Subarray (Medium)"""


def max_sub_array(nums: list[int]) -> int:
    """
    Kadane's algorithm for maximum contiguous subarray sum.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    best = nums[0]
    curr = 0
    for num in nums:
        curr = max(num, curr + num)
        best = max(best, curr)
    return best
