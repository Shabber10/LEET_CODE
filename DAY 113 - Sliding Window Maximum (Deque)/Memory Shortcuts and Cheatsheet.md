# ⚡ Day 113 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Take your time on this extended topic. Read the problem, trace 2 examples on paper, and review complexity.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(1) or O(k)`

## 3. Interview Q&A (Self-Check)
**Q1. Why is a `while` loop inside a `for` loop still `O(n)`?**
- *Answer:* Because `left` only ever moves forward (`0` to `n`), so across the entire run `left` moves at most `n` times total.

**Q2. When do I use Sliding Window vs Two Pointers?**
- *Answer:* Use **Sliding Window** for *contiguous* subarrays/substrings; use **Opposite-End Two Pointers** on *sorted* arrays for pairs.
