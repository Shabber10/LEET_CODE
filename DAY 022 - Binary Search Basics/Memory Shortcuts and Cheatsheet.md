# ⚡ Day 022 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Use `mid = left + (right - left) // 2` and adjust bounds by `mid + 1` or `mid - 1`.

## 2. Complexity Snapshot
- **Optimal Time:** `O(log n)`
- **Optimal Space:** `O(1)`

## 3. Interview Q&A (Self-Check)
**Q1. Why write `left + (right - left) // 2` instead of `(left + right) // 2`?**
- *Answer:* In Python ints don't overflow, but it's a great habit for Java/C++ interviews where `left + right` can overflow 32-bit int.
