# ⚡ Day 011 Memory Shortcuts: Prefix & Suffix Products

- **One-Line Rule:** Build prefix products left-to-right, then multiply suffix products right-to-left.
- **Target Complexity:** Time `O(n) or O(n log n)`, Space `O(1) to O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
