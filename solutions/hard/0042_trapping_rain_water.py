"""42. Trapping Rain Water (Hard)"""


def trap(height: list[int]) -> int:
    """
    Two-pointer O(1) space solution for trapped rainwater.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not height:
        return 0
    left, right = 0, len(height) - 1
    left_max, right_max = height[left], height[right]
    water = 0
    while left < right:
        if left_max < right_max:
            left += 1
            left_max = max(left_max, height[left])
            water += left_max - height[left]
        else:
            right -= 1
            right_max = max(right_max, height[right])
            water += right_max - height[right]
    return water
