# ⚡ Day 055 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Use XOR (`a ^ a = 0`) and `n & (n - 1)` to clear the lowest set bit.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(1)`

## 3. Interview Q&A (Self-Check)
**Q1. What does `n & (n - 1)` do?**
- *Answer:* It clears the lowest set `1`-bit in `n`—used to count 1-bits and check powers of 2.
