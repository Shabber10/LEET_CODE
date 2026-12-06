# ⚡ Day 155 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Take your time on this extended topic. Read the problem, trace 2 examples on paper, and review complexity.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(1)`

## 3. Interview Q&A (Self-Check)
**Q1. Why use `dummy = ListNode(0, head)`?**
- *Answer:* Whenever the head node itself might be deleted or moved, `dummy.next` safely tracks the new head.
