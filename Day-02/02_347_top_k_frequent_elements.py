"""
Problem 347: Top K Frequent Elements
Difficulty: Medium
LeetCode URL: https://leetcode.com/problems/top-k-frequent-elements/

====================================================================
1. PROBLEM SUMMARY
====================================================================
Return the `k` most frequent elements in `nums`.

Example:
    Input: nums = [1,1,1,2,2,3], k = 2 -> Output: [1, 2]

====================================================================
2. BEGINNER INTUITION (Brute Force -> Optimal)
====================================================================
- Brute Force: Count with `Counter(nums)`, then sort all unique items by frequency -> O(n log n).
- Optimal Idea: Bucket Sort: create `buckets = [[] for _ in range(len(nums) + 1)]`, place each number at `buckets[freq]`, and collect from highest frequency down.

Step-by-Step Walkthrough:
    freq={1:3, 2:2, 3:1} -> buckets[3]=[1], buckets[2]=[2], buckets[1]=[3] -> top 2 = [1, 2].

====================================================================
3. COMPLEXITY
====================================================================
- Time Complexity:  O(n)
- Space Complexity: O(n)
"""


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # TODO: Implement the optimal solution described above!
        pass


if __name__ == "__main__":
    sol = Solution()
    print(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2))  # Expected: [1, 2]
