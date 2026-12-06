# ⚡ Day 130 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Re-solve `329. Longest Increasing Path in a Matrix` from scratch without looking at notes, and write down edge cases.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(n)`

## 3. Interview Q&A (Self-Check)
**Q1. Why do we check `if need in seen:` BEFORE `seen[num] = i`?**
- *Answer:* So we don't accidentally match an element with itself when `target = 2 * num`.

**Q2. Can we use a `set` instead of a `dict` here?**
- *Answer:* Only if we just need `True/False`. Because we need the *index*, we must store `{value: index}` in a `dict`.
