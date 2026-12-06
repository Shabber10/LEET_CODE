# ⚡ Day 003 Memory Shortcuts: Hash Maps & The Complement Pattern

- **One-Line Rule:** Store `{value: index}` in a `dict` so you can look up `target - num` in O(1).
- **Target Complexity:** Time `O(n)`, Space `O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
