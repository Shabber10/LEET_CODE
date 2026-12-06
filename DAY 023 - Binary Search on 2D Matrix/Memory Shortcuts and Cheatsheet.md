# ⚡ Day 023 Memory Shortcuts: Binary Search on 2D Matrix

- **One-Line Rule:** Treat an `m x n` sorted matrix as a 1D array using `row = mid // n, col = mid % n`.
- **Target Complexity:** Time `O(log n)`, Space `O(1)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
