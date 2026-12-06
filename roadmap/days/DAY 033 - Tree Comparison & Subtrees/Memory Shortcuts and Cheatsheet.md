# ⚡ Day 033 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Write an `isSameTree(p, q)` helper and reuse it at every node.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(h) (height of tree)`

## 3. Interview Q&A (Self-Check)
**Q1. When should I pick BFS over DFS on a tree?**
- *Answer:* Use **BFS** (`deque`) when the problem mentions *levels*, *right side view*, or *minimum depth*.
