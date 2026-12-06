# ⚡ Day 024 Memory Shortcuts: Binary Search on Rotated Arrays

- **One-Line Rule:** Check which half (`[l..mid]` or `[mid..r]`) is sorted, then decide where target lies.
- **Target Complexity:** Time `O(log n)`, Space `O(1)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
