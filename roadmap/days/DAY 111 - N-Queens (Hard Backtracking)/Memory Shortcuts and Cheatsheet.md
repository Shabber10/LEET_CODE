# ⚡ Day 111 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Take your time on this extended topic. Read the problem, trace 2 examples on paper, and review complexity.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n * 2^n)`
- **Optimal Space:** `O(n) recursion stack`

## 3. Interview Q&A (Self-Check)
**Q1. Why `res.append(path[:])` instead of `res.append(path)`?**
- *Answer:* `path` is mutated in-place; without `path[:]` every entry in `res` points to the same final empty list `[]`.
