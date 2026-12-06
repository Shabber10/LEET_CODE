# ⚡ Day 039 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Template: `path.append(x)` -> recurse -> `path.pop()`, and append `path[:]`.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n * 2^n)`
- **Optimal Space:** `O(n) recursion stack`

## 3. Interview Q&A (Self-Check)
**Q1. Why `res.append(path[:])` instead of `res.append(path)`?**
- *Answer:* `path` is mutated in-place; without `path[:]` every entry in `res` points to the same final empty list `[]`.
