# ⚡ Day 026 Memory Shortcuts: Linked List Fundamentals

- **One-Line Rule:** Save `nxt = curr.next` before flipping `curr.next = prev`.
- **Target Complexity:** Time `O(n)`, Space `O(1)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
