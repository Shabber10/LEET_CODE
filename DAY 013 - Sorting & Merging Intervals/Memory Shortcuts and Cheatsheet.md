# ⚡ Day 013 Memory Shortcuts: Sorting & Merging Intervals

- **One-Line Rule:** Sort by start time `intervals.sort(key=lambda x: x[0])`, then merge overlapping ends.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
