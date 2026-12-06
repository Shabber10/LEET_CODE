# ⚡ Day 044 Memory Shortcuts: Graph Cloning & Multi-Source BFS

- **One-Line Rule:** Push all rotten oranges into `deque` at minute 0 for simultaneous BFS.
- **Target Complexity:** Time `O(V + E)`, Space `O(V)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
