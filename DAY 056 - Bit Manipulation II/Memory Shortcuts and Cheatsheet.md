# ⚡ Day 056 Memory Shortcuts: Bit Manipulation II

- **One-Line Rule:** Compute `dp[i] = dp[i >> 1] + (i & 1)` for Counting Bits in O(n).
- **Target Complexity:** Time `O(n)`, Space `O(1)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
