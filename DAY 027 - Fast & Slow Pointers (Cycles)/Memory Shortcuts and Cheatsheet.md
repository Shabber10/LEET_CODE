# ⚡ Day 027 Memory Shortcuts: Fast & Slow Pointers (Cycles)

- **One-Line Rule:** If `fast` moves 2 steps and `slow` moves 1 step, they meet if a cycle exists.
- **Target Complexity:** Time `O(n) or O(n log n)`, Space `O(1) to O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
