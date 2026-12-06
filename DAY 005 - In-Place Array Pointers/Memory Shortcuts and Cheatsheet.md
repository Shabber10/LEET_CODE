# ⚡ Day 005 Memory Shortcuts: In-Place Array Pointers

- **One-Line Rule:** Use a slow `write` pointer to overwrite non-zero elements in-place with O(1) space.
- **Target Complexity:** Time `O(n) or O(n log n)`, Space `O(1) to O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
