"""322. Coin Change (Medium)"""


def coin_change(coins: list[int], amount: int) -> int:
    """
    Minimum coins needed to make amount using bottom-up DP.
    Time Complexity: O(amount * len(coins))
    Space Complexity: O(amount)
    """
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if a - c >= 0:
                dp[a] = min(dp[a], 1 + dp[a - c])
    return dp[amount] if dp[amount] <= amount else -1
