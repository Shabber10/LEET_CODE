"""283. Move Zeroes (Easy)"""


def move_zeroes(nums: list[int]) -> None:
    """
    Move all 0s to the end in-place while preserving relative order.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
