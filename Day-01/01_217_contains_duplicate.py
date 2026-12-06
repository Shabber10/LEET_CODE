"""
Problem 217: Contains Duplicate
Difficulty: Easy
LeetCode URL: https://leetcode.com/problems/contains-duplicate/

====================================================================
1. PROBLEM SUMMARY
====================================================================
Given an integer array `nums`, return `True` if any value appears at least twice, and `False` if every element is distinct.

Example:
    Input: nums = [1, 2, 3, 1] -> Output: True

====================================================================
2. BEGINNER INTUITION (Brute Force -> Optimal)
====================================================================
- Brute Force: Compare every pair `(i, j)` with two nested loops -> O(n^2) time, O(1) space (too slow for n = 10^5).
- Optimal Idea: Use a `set` (`seen`). Loop through `nums`: if `x in seen`, return `True`; otherwise `seen.add(x)`.

Step-by-Step Walkthrough:
    nums = [1, 2, 3, 1] -> seen={1} -> seen={1,2} -> seen={1,2,3} -> 1 is in seen! Return True.

====================================================================
3. COMPLEXITY
====================================================================
- Time Complexity:  O(n)
- Space Complexity: O(n)
"""


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # TODO: Implement the optimal solution described above!
        pass


if __name__ == "__main__":
    sol = Solution()
    print(sol.containsDuplicate([1, 2, 3, 1]))  # Expected: True
    print(sol.containsDuplicate([1, 2, 3, 4]))  # Expected: False
