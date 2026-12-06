# ⚡ Day 042 Memory Shortcuts: Backtracking on Grids

- **One-Line Rule:** Temporarily mark `board[r][c] = '#'` before recursing, then restore it.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
