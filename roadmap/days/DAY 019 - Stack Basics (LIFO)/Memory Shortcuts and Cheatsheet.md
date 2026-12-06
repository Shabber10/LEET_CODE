# ⚡ Day 019 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Use a Python `list` with `append()` and `pop()`; map closing brackets to opening ones.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(n)`

## 3. Interview Q&A (Self-Check)
**Q1. Why check `if not stack:` before `stack.pop()`?**
- *Answer:* If the string starts with `')'`, calling `pop()` on an empty list raises `IndexError`.
