# ⚡ Day 051 Memory Shortcuts: 1D DP (Coin Change)

- **One-Line Rule:** Initialize `dp = [float('inf')] * (amount + 1)` with `dp[0] = 0`.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
