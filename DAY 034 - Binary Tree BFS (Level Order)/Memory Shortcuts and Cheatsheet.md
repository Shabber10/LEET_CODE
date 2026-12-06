# ⚡ Day 034 Memory Shortcuts: Binary Tree BFS (Level Order)

- **One-Line Rule:** Use `collections.deque([root])` and loop `for _ in range(len(q)):` per level.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
