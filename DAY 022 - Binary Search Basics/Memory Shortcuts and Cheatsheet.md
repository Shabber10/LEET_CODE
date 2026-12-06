# ⚡ Day 022 Memory Shortcuts: Binary Search Basics

- **One-Line Rule:** Use `mid = left + (right - left) // 2` and adjust bounds by `mid + 1` or `mid - 1`.
- **Target Complexity:** Time `O(log n)`, Space `O(1)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
