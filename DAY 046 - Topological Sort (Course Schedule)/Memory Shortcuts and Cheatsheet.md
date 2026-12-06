# ⚡ Day 046 Memory Shortcuts: Topological Sort (Course Schedule)

- **One-Line Rule:** Track `indegree` counts and process 0-indegree nodes with a `deque`.
- **Target Complexity:** Time `O(V + E)`, Space `O(V)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
