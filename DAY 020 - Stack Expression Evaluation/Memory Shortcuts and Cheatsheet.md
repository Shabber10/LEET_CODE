# ⚡ Day 020 Memory Shortcuts: Stack Expression Evaluation

- **One-Line Rule:** Pop two operands when you see `+ - * /` and push the result back.
- **Target Complexity:** Time `O(n)`, Space `O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
