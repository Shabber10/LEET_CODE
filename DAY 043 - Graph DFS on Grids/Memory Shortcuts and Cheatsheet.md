# ⚡ Day 043 Memory Shortcuts: Graph DFS on Grids

- **One-Line Rule:** Use 4-directional offsets `[(1,0), (-1,0), (0,1), (0,-1)]` + `visited`.
- **Target Complexity:** Time `O(V + E)`, Space `O(V)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
