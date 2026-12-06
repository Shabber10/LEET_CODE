# ⚡ Day 055 Memory Shortcuts: Bit Manipulation Basics

- **One-Line Rule:** Use XOR (`a ^ a = 0`) and `n & (n - 1)` to clear the lowest set bit.
- **Target Complexity:** Time `O(n)`, Space `O(1)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
