# ⚡ Day 054 Memory Shortcuts: 2D DP (Longest Common Subsequence)

- **One-Line Rule:** If `s1[i] == s2[j]`: `1 + dp(i+1, j+1)` else `max(dp(i+1, j), dp(i, j+1))`.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
