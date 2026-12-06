# ⚡ Day 052 Memory Shortcuts: 1D DP (Subsequences)

- **One-Line Rule:** For LIS, `dp[i] = 1 + max(dp[j] for j < i if nums[j] < nums[i])`.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
