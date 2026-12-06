"""
Problem 242: Valid Anagram
Difficulty: Easy
LeetCode URL: https://leetcode.com/problems/valid-anagram/

====================================================================
1. PROBLEM SUMMARY
====================================================================
Given two strings `s` and `t`, return `True` if `t` is an anagram of `s` (same characters with same frequencies).

Example:
    Input: s = 'anagram', t = 'nagaram' -> Output: True

====================================================================
2. BEGINNER INTUITION (Brute Force -> Optimal)
====================================================================
- Brute Force: Sort both strings `sorted(s) == sorted(t)` -> O(n log n) time, O(n) space.
- Optimal Idea: If `len(s) != len(t)`, return `False`. Count character frequencies with `collections.Counter(s) == Counter(t)` (or a `dict`).

Step-by-Step Walkthrough:
    Counter('anagram') == {'a':3,'n':1,'g':1,'r':1,'m':1} == Counter('nagaram') -> True.

====================================================================
3. COMPLEXITY
====================================================================
- Time Complexity:  O(n)
- Space Complexity: O(1) (at most 26 lowercase letters)
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # TODO: Implement the optimal solution described above!
        pass


if __name__ == "__main__":
    sol = Solution()
    print(sol.isAnagram('anagram', 'nagaram'))  # Expected: True
    print(sol.isAnagram('rat', 'car'))          # Expected: False
