# ⚡ Day 010 Memory Shortcuts: Grouping with Hash Maps

- **One-Line Rule:** Use `collections.defaultdict(list)` keyed by sorted word or 26-char count tuple.
- **Target Complexity:** Time `O(n) or O(n log n)`, Space `O(1) to O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
