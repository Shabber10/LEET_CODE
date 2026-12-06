# ⚡ Day 082 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Re-solve `138. Copy List with Random Pointer` from scratch without looking at notes, and write down edge cases.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(1)`

## 3. Interview Q&A (Self-Check)
**Q1. Why use `dummy = ListNode(0, head)`?**
- *Answer:* Whenever the head node itself might be deleted or moved, `dummy.next` safely tracks the new head.
