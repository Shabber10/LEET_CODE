# ⚡ Day 046 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Track `indegree` counts and process 0-indegree nodes with a `deque`.

## 2. Complexity Snapshot
- **Optimal Time:** `O(rows * cols)`
- **Optimal Space:** `O(rows * cols)`

## 3. Interview Q&A (Self-Check)
**Q1. In BFS, should I add `(r, c)` to `visited` when pushing or when popping?**
- *Answer:* Always **when pushing**! Otherwise the same cell can be pushed multiple times by neighbors.
