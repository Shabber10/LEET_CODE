# ⚡ Day 025 Memory Shortcuts: Binary Search on Answer Space

- **One-Line Rule:** Binary search over eating speed `k` using `math.ceil(p / k)`.
- **Target Complexity:** Time `O(log n)`, Space `O(1)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
