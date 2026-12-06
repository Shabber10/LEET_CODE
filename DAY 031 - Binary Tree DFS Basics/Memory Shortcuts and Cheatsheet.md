# ⚡ Day 031 Memory Shortcuts: Binary Tree DFS Basics

- **One-Line Rule:** Solve recursively for `root.left` and `root.right`, then combine at `root`.
- **Target Complexity:** Time `O(n)`, Space `O(h) DFS / O(w) BFS`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
