# ⚡ Day 086 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Re-solve `1011. Capacity To Ship Packages Within D Days` from scratch without looking at notes, and write down edge cases.

## 2. Complexity Snapshot
- **Optimal Time:** `O(log n)`
- **Optimal Space:** `O(1)`

## 3. Interview Q&A (Self-Check)
**Q1. Why write `left + (right - left) // 2` instead of `(left + right) // 2`?**
- *Answer:* In Python ints don't overflow, but it's a great habit for Java/C++ interviews where `left + right` can overflow 32-bit int.
