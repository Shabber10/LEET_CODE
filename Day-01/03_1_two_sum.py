"""
Problem 1: Two Sum
Difficulty: Easy
LeetCode URL: https://leetcode.com/problems/two-sum/

====================================================================
1. PROBLEM SUMMARY
====================================================================
Given an array `nums` and an integer `target`, return indices of the two numbers that add up to `target`.

Example:
    Input: nums = [2, 7, 11, 15], target = 9 -> Output: [0, 1]

====================================================================
2. BEGINNER INTUITION (Brute Force -> Optimal)
====================================================================
- Brute Force: Try every pair `(i, j)` and check `nums[i] + nums[j] == target` -> O(n^2) time.
- Optimal Idea: Store `{value: index}` in a `dict` (`seen`). For each `(i, num)`, compute `need = target - num`. If `need in seen`, return `[seen[need], i]`.

Step-by-Step Walkthrough:
    target=9: i=0, num=2, need=7 (not in seen) -> seen={2:0}. i=1, num=7, need=2 (in seen!) -> return [0, 1].

====================================================================
3. COMPLEXITY
====================================================================
- Time Complexity:  O(n)
- Space Complexity: O(n)
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # TODO: Implement the optimal solution described above!
        pass


if __name__ == "__main__":
    sol = Solution()
    print(sol.twoSum([2, 7, 11, 15], 9))  # Expected: [0, 1]
    print(sol.twoSum([3, 2, 4], 6))       # Expected: [1, 2]
