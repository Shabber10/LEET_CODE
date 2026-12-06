# ⚡ Day 009 Memory Shortcuts: Two Pointers on Sorted Arrays

- **One-Line Rule:** If sum < target move `left += 1`; if sum > target move `right -= 1`.
- **Target Complexity:** Time `O(n)`, Space `O(1)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
