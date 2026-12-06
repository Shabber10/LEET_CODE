# ⚡ Day 039 Memory Shortcuts: Backtracking (Subsets)

- **One-Line Rule:** Template: `path.append(x)` -> recurse -> `path.pop()`, and append `path[:]`.
- **Check Constraints First:** If `n <= 10^5`, avoid O(n²) nested loops.
- **Checklist Before Submit:** Empty input? Single element? Duplicates? Negative numbers?
