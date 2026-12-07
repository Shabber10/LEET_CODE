# ⚡ Day 118 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Re-solve `84. Largest Rectangle in Histogram` from scratch without looking at notes, and write down edge cases.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(n)`

## 3. Interview Q&A (Self-Check)
**Q1. Why check `if not stack:` before `stack.pop()`?**
- *Answer:* If the string starts with `')'`, calling `pop()` on an empty list raises `IndexError`.
