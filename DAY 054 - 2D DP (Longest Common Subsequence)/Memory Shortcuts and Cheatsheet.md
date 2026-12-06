# ⚡ Day 054 Memory Shortcuts: 2D DP (Longest Common Subsequence)

- **One-Line Rule:** If `s1[i] == s2[j]`: `1 + dp(i+1, j+1)` else `max(dp(i+1, j), dp(i, j+1))`.
- **Target Complexity:** Time `O(states * transition)`, Space `O(states)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
