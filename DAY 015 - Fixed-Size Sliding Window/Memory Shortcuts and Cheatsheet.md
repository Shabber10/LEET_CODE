# ⚡ Day 015 Memory Shortcuts: Fixed-Size Sliding Window

- **One-Line Rule:** Add `nums[r]` and subtract `nums[r - k]` once window reaches size `k`.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
