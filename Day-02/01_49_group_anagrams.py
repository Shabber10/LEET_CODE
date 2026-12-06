"""
Problem 49: Group Anagrams
Difficulty: Medium
LeetCode URL: https://leetcode.com/problems/group-anagrams/

====================================================================
1. PROBLEM SUMMARY
====================================================================
Group an array of strings `strs` into lists of anagrams.

Example:
    Input: ['eat','tea','tan','ate','nat','bat'] -> Output: [['eat','tea','ate'],['tan','nat'],['bat']]

====================================================================
2. BEGINNER INTUITION (Brute Force -> Optimal)
====================================================================
- Brute Force: Compare every string with every other string to check if they are anagrams -> O(n^2 * k).
- Optimal Idea: Use `defaultdict(list)`. Use a 26-letter frequency tuple (or `''.join(sorted(word))`) as the dictionary key, and append `word` to `groups[key]`.

Step-by-Step Walkthrough:
    'eat' -> key='aet' -> groups['aet']=['eat']; 'tea' -> key='aet' -> groups['aet']=['eat','tea'].

====================================================================
3. COMPLEXITY
====================================================================
- Time Complexity:  O(n * k log k) with sorting, or O(n * k) with 26-count tuple
- Space Complexity: O(n * k)
"""


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # TODO: Implement the optimal solution described above!
        pass


if __name__ == "__main__":
    sol = Solution()
    print(sol.groupAnagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']))
