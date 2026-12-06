"""70. Climbing Stairs (Easy)"""


def climb_stairs(n: int) -> int:
    """
    Count distinct ways to climb n stairs taking 1 or 2 steps.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n <= 2:
        return n
    prev2, prev1 = 1, 2
    for _ in range(3, n + 1):
        prev2, prev1 = prev1, prev2 + prev1
    return prev1
