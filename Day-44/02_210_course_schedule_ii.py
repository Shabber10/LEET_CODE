"""
Problem 210: Course Schedule II
Difficulty: Medium
LeetCode URL: https://leetcode.com/problems/course-schedule-ii/

====================================================================
1. PROBLEM SUMMARY
====================================================================
Open the LeetCode URL above, read the problem statement, and trace
Example 1 by hand before writing any code.

====================================================================
2. BEGINNER INTUITION (Brute Force -> Optimal)
====================================================================
- Pattern: Topological Sort (Kahn's BFS & Cycle Detection)
- Key Hint: Track `indegree` array; start BFS from all nodes with `indegree == 0`.

How to approach it:
1. Brute Force: Write down the simplest obvious solution first (even if O(n^2)).
2. Bottleneck: Identify what work is being repeated.
3. Optimize: Apply today's pattern (Topological Sort (Kahn's BFS & Cycle Detection)) to remove the repeated work.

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
    print("Ready to practice: 210. Course Schedule II")
