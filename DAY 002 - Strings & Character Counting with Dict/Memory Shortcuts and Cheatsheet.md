# ⚡ Day 002 Memory Shortcuts: Strings & Character Counting with Dict

- **One-Line Rule:** Use `collections.Counter(s)` to count character frequencies in O(n) time.
- **Target Complexity:** Time `O(n)`, Space `O(1) (at most 26 letters)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
