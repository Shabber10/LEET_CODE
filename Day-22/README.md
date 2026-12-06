# Day 22: Fast & Slow Pointers

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
A **Linked List** is a chain of `ListNode(val, next)` objects in memory—unlike arrays, you cannot jump to `head[3]`; you must walk `.next` pointers. **Recursion** solves a problem by breaking it into a smaller version of itself until it hits a **base case**.

**Today's Focus (Fast & Slow Pointers):**
> 💡 Move `slow` by 1 and `fast` by 2 to find midpoints, cycles, or the kth node from the end.

## 2. When to Use This Pattern
- Reversing, merging, or reordering linked nodes in `O(1)` extra space.
- Detecting cycles or finding the midpoint in one pass (**Fast & Slow Pointers**).
- Problems with natural self-similar subproblems (Factorial, Fibonacci, tree/list traversal).

## 3. Reusable Python Template
```python
# Reverse Linked List & Dummy Node Pattern
dummy = ListNode(0, head)
prev, curr = None, head
while curr:
    nxt = curr.next      # 1. Save next
    curr.next = prev     # 2. Reverse pointer
    prev = curr          # 3. Advance prev
    curr = nxt           # 4. Advance curr
return prev
```

## 4. Common Beginner Mistakes to Avoid
- ⚠️ Losing the rest of the list when reversing: always save `nxt = curr.next` *before* changing `curr.next = prev`!
- ⚠️ Forgetting a `dummy = ListNode(0)` node when the head of the list might change.
- ⚠️ Missing the base case in recursion (`if not head: return None`), causing `RecursionError`.

## 5. Today's LeetCode Problems
| # | Problem | Difficulty | File | Status |
|---|---|---|---|---|
| 143 | [Reorder List](https://leetcode.com/problems/reorder-list/) | Medium | [`01_143_reorder_list.py`](./01_143_reorder_list.py) | ⬜ |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | [`02_19_remove_nth_node_from_end_of_list.py`](./02_19_remove_nth_node_from_end_of_list.py) | ⬜ |
| 287 | [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Medium | [`03_287_find_the_duplicate_number.py`](./03_287_find_the_duplicate_number.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
