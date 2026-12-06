# ⚡ Day 033 Memory Shortcuts: Tree Comparison & Subtrees

- **One-Line Rule:** Write an `isSameTree(p, q)` helper and reuse it at every node.
- **Target Complexity:** Time `O(n)`, Space `O(h) DFS / O(w) BFS`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
