# ⚡ Day 051 Memory Shortcuts: 1D DP (Coin Change)

- **One-Line Rule:** Initialize `dp = [float('inf')] * (amount + 1)` with `dp[0] = 0`.
- **Target Complexity:** Time `O(states * transition)`, Space `O(states)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
