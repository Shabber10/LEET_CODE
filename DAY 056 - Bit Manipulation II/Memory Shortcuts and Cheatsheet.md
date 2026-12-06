# ⚡ Day 056 Memory Shortcuts: Bit Manipulation II

- **One-Line Rule:** Compute `dp[i] = dp[i >> 1] + (i & 1)` for Counting Bits in O(n).
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
