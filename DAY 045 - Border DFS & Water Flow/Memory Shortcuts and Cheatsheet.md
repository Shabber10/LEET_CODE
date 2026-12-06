# ⚡ Day 045 Memory Shortcuts: Border DFS & Water Flow

- **One-Line Rule:** Start DFS from ocean borders inward instead of from every cell outward.
- **Target Complexity:** Time `O(V + E)`, Space `O(V)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
