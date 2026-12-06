# ⚡ Day 004 Memory Shortcuts: Array Traversal & Running Minimum

- **One-Line Rule:** Track the minimum price seen so far while scanning left-to-right in one pass.
- **Target Complexity:** Time `O(n) or O(n log n)`, Space `O(1) to O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
