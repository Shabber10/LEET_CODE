# ⚡ Day 008 Memory Shortcuts: Two Pointers From Both Ends

- **One-Line Rule:** Start `left = 0`, `right = len(s) - 1` and move inward skipping non-alphanumeric chars.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
