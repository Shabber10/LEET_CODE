# ⚡ Day 016 Memory Shortcuts: Variable Sliding Window (Substrings)

- **One-Line Rule:** Keep a `set` of chars in the current window; shrink `left` while duplicate exists.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
