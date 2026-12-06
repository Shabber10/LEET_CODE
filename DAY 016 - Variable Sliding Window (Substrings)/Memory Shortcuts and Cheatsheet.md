# ⚡ Day 016 Memory Shortcuts: Variable Sliding Window (Substrings)

- **One-Line Rule:** Keep a `set` of chars in the current window; shrink `left` while duplicate exists.
- **Target Complexity:** Time `O(n)`, Space `O(k) or O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
