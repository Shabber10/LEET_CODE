# ⚡ Day 014 Memory Shortcuts: Phase 1 Review & Set Sequences

- **One-Line Rule:** Put numbers in a `set`; only start counting a sequence if `num - 1 not in num_set`.
- **Target Complexity:** Time `O(n) or O(n log n)`, Space `O(1) to O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
