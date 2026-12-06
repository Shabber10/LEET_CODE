# ⚡ Day 024 Memory Shortcuts: Binary Search on Rotated Arrays

- **One-Line Rule:** Check which half (`[l..mid]` or `[mid..r]`) is sorted, then decide where target lies.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
