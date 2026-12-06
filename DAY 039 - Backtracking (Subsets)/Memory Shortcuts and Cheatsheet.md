# ⚡ Day 039 Memory Shortcuts: Backtracking (Subsets)

- **One-Line Rule:** Template: `path.append(x)` -> recurse -> `path.pop()`, and append `path[:]`.
- **Target Complexity:** Time `O(n * 2^n) or O(n * n!)`, Space `O(n) recursion depth`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
