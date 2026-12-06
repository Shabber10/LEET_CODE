# ⚡ Day 020 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Pop two operands when you see `+ - * /` and push the result back.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(n)`

## 3. Interview Q&A (Self-Check)
**Q1. Why check `if not stack:` before `stack.pop()`?**
- *Answer:* If the string starts with `')'`, calling `pop()` on an empty list raises `IndexError`.
