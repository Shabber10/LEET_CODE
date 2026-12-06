# ⚡ Day 044 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Push all rotten oranges into `deque` at minute 0 for simultaneous BFS.

## 2. Complexity Snapshot
- **Optimal Time:** `O(rows * cols)`
- **Optimal Space:** `O(rows * cols)`

## 3. Interview Q&A (Self-Check)
**Q1. In BFS, should I add `(r, c)` to `visited` when pushing or when popping?**
- *Answer:* Always **when pushing**! Otherwise the same cell can be pushed multiple times by neighbors.
