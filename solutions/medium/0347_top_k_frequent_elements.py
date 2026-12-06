"""347. Top K Frequent Elements (Medium)"""
from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """
    Return k most frequent elements using Bucket Sort.
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    counts = Counter(nums)
    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
    for num, freq in counts.items():
        buckets[freq].append(num)
    res: list[int] = []
    for freq in range(len(buckets) - 1, 0, -1):
        for num in buckets[freq]:
            res.append(num)
            if len(res) == k:
                return res
    return res
