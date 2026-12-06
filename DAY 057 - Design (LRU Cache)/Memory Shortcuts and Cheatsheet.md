# ⚡ Day 057 Memory Shortcuts: Design (LRU Cache)

- **One-Line Rule:** Combine `dict` + Doubly Linked List (or `OrderedDict`) for O(1) `get` and `put`.
- **Target Complexity:** Time `O(n) or O(n log n)`, Space `O(1) to O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
