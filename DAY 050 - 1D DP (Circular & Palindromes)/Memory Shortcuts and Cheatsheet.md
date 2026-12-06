# ⚡ Day 050 Memory Shortcuts: 1D DP (Circular & Palindromes)

- **One-Line Rule:** Reuse `House Robber` helper on `nums[1:]` and `nums[:-1]`.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
