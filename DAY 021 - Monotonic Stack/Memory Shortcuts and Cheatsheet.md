# ⚡ Day 021 Memory Shortcuts: Monotonic Stack

- **One-Line Rule:** Keep indices in a decreasing stack; pop when a warmer temperature arrives.
- **Target Complexity:** Time `O(n)`, Space `O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
