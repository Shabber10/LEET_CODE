"""238. Product of Array Except Self (Medium)"""


def product_except_self(nums: list[int]) -> list[int]:
    """
    Return array where output[i] is product of all elements except nums[i].
    Time Complexity: O(n)
    Space Complexity: O(1) auxiliary (excluding output)
    """
    n = len(nums)
    res = [1] * n
    prefix = 1
    for i in range(n):
        res[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        res[i] *= suffix
        suffix *= nums[i]
    return res
