# ⚡ Day 040 Memory Shortcuts: Backtracking (Combinations)

- **One-Line Rule:** Pass `start` index so you never reuse earlier elements in reverse order.
- **Target Complexity:** Time `O(n * 2^n) or O(n * n!)`, Space `O(n) recursion depth`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
