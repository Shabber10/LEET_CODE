# ⚡ Day 032 Memory Shortcuts: Tree Diameter & Balance

- **One-Line Rule:** Return height from DFS while updating a global/nonlocal `best` diameter.
- **Target Complexity:** Time `O(n)`, Space `O(h) DFS / O(w) BFS`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
