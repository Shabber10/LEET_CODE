"""
Problem 1343: Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold
Difficulty: Medium
LeetCode URL: https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/

====================================================================
1. PROBLEM SUMMARY
====================================================================
Open the LeetCode URL above, read the problem statement, and trace
Example 1 by hand before writing any code.

====================================================================
2. BEGINNER INTUITION (Brute Force -> Optimal)
====================================================================
- Pattern: Fixed-Size Sliding Window
- Key Hint: Maintain a window of size `k`: add `nums[r]`, and when `r - l + 1 == k`, update answer and remove `nums[l]`.

How to approach it:
1. Brute Force: Write down the simplest obvious solution first (even if O(n^2)).
2. Bottleneck: Identify what work is being repeated.
3. Optimize: Apply today's pattern (Fixed-Size Sliding Window) to remove the repeated work.

My Explanation (fill in after solving):
- Key Idea: ...
- Edge Cases: ...

====================================================================
3. COMPLEXITY
====================================================================
- Time Complexity:  O(?)
- Space Complexity: O(?)
"""


class Solution:
    def solve(self):
        # TODO: Copy the exact method signature from LeetCode and implement your solution.
        pass


if __name__ == "__main__":
    sol = Solution()
    print("Ready to practice: 1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold")
