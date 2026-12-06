# ⚡ Day 013 Memory Shortcuts: Sorting & Merging Intervals

- **One-Line Rule:** Sort by start time `intervals.sort(key=lambda x: x[0])`, then merge overlapping ends.
- **Target Complexity:** Time `O(n) or O(n log n)`, Space `O(1) to O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
