# ⚡ Day 006 Memory Shortcuts: Boyer-Moore Voting & Frequency Basics

- **One-Line Rule:** Track a candidate and count; reset candidate when count hits 0.
- **Target Complexity:** Time `O(n) or O(n log n)`, Space `O(1) to O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
