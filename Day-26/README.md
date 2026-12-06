# Day 26: Phase 4 Review

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
A **Linked List** is a chain of `ListNode(val, next)` objects in memory—unlike arrays, you cannot jump to `head[3]`; you must walk `.next` pointers. **Recursion** solves a problem by breaking it into a smaller version of itself until it hits a **base case**.

**Today's Focus (Phase 4 Review):**
> 💡 Review in-place reversal and two-pointer intersection tricks on linked lists.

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
| 234 | [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) | Easy | [`01_234_palindrome_linked_list.py`](./01_234_palindrome_linked_list.py) | ⬜ |
| 160 | [Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/) | Easy | [`02_160_intersection_of_two_linked_lists.py`](./02_160_intersection_of_two_linked_lists.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
