# ⚡ Day 034 Memory Shortcuts: Binary Tree BFS (Level Order)

- **One-Line Rule:** Use `collections.deque([root])` and loop `for _ in range(len(q)):` per level.
- **Target Complexity:** Time `O(n)`, Space `O(h) DFS / O(w) BFS`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
