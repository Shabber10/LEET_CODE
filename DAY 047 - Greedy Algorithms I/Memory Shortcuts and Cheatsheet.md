# ⚡ Day 047 Memory Shortcuts: Greedy Algorithms I

- **One-Line Rule:** Track the farthest reachable index `max_reach` as you scan left-to-right.
- **Target Complexity:** Time `O(n) or O(n log n)`, Space `O(1) to O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
