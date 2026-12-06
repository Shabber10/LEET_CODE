# ⚡ Day 008 Memory Shortcuts: Two Pointers From Both Ends

- **One-Line Rule:** Start `left = 0`, `right = len(s) - 1` and move inward skipping non-alphanumeric chars.
- **Target Complexity:** Time `O(n)`, Space `O(1)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
