# ⚡ Day 008 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Start `left = 0`, `right = len(s) - 1` and move inward skipping non-alphanumeric chars.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(1)`

## 3. Interview Q&A (Self-Check)
**Q1. Why does opposite-end Two Pointers require a sorted array?**
- *Answer:* Sorting guarantees that moving `left` right increases the sum and moving `right` left decreases it.
