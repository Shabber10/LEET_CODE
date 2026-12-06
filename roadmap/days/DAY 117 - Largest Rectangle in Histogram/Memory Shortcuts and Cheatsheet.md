# ⚡ Day 117 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Take your time on this extended topic. Read the problem, trace 2 examples on paper, and review complexity.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(n)`

## 3. Interview Q&A (Self-Check)
**Q1. Why check `if not stack:` before `stack.pop()`?**
- *Answer:* If the string starts with `')'`, calling `pop()` on an empty list raises `IndexError`.
