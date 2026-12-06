# ⚡ Day 053 Memory Shortcuts: 2D DP (Grids)

- **One-Line Rule:** `dp[r][c] = dp[r-1][c] + dp[r][c-1]` for grid path counting.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
