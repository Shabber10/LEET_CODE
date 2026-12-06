"""121. Best Time to Buy and Sell Stock (Easy)"""


def max_profit(prices: list[int]) -> int:
    """
    Return maximum profit from a single buy-sell transaction.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    min_price = float("inf")
    best = 0
    for price in prices:
        if price < min_price:
            min_price = price
        else:
            best = max(best, int(price - min_price))
    return best
