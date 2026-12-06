# ⚡ Day 053 Memory Shortcuts: 2D DP (Grids)

- **One-Line Rule:** `dp[r][c] = dp[r-1][c] + dp[r][c-1]` for grid path counting.
- **Target Complexity:** Time `O(states * transition)`, Space `O(states)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
