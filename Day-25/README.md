# Day 25: Recursion Fundamentals

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
A **Linked List** is a chain of `ListNode(val, next)` objects in memory—unlike arrays, you cannot jump to `head[3]`; you must walk `.next` pointers. **Recursion** solves a problem by breaking it into a smaller version of itself until it hits a **base case**.

**Today's Focus (Recursion Fundamentals):**
> 💡 Every recursive function needs a clear base case and a smaller subproblem converging toward it.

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
| 509 | [Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) | Easy | [`01_509_fibonacci_number.py`](./01_509_fibonacci_number.py) | ⬜ |
| 50 | [Pow(x, n)](https://leetcode.com/problems/powx-n/) | Medium | [`02_50_pow_x_n.py`](./02_50_pow_x_n.py) | ⬜ |
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | [`03_70_climbing_stairs.py`](./03_70_climbing_stairs.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
