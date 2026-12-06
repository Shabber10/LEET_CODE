# Day 14: Stack Fundamentals

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
A **Stack** is Last-In, First-Out (LIFO)—like a stack of plates (`append` / `pop` on a Python `list`). A **Monotonic Stack** keeps elements in sorted order by popping anything that violates the order. **Binary Search** cuts a sorted search space in half every step (`O(log n)` time instead of `O(n)`).

**Today's Focus (Stack Fundamentals):**
> 💡 Use a Python `list` as a stack (`append()` to push, `pop()` to pop, `stack[-1]` to peek).

## 2. When to Use This Pattern
- Matching brackets, undo operations, or nested expressions → **Stack**.
- Finding the *next greater* or *next smaller* element for each item → **Monotonic Stack**.
- Searching in a sorted array, rotated sorted array, or finding a min/max valid threshold → **Binary Search**.

## 3. Reusable Python Template
```python
# Binary Search Template (O(log n) time, O(1) space)
left, right = 0, len(nums) - 1
while left <= right:
    mid = left + (right - left) // 2
    if nums[mid] == target:
        return mid
    elif nums[mid] < target:
        left = mid + 1
    else:
        right = mid - 1
return -1
```

## 4. Common Beginner Mistakes to Avoid
- ⚠️ Checking `stack[-1]` without checking `if stack:` first (causes `IndexError`).
- ⚠️ Infinite loop in Binary Search: always use `mid = left + (right - left) // 2` and move `left = mid + 1` or `right = mid - 1`.
- ⚠️ Storing values instead of *indices* in a monotonic stack when you need distances (like Daily Temperatures).

## 5. Today's LeetCode Problems
| # | Problem | Difficulty | File | Status |
|---|---|---|---|---|
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | [`01_20_valid_parentheses.py`](./01_20_valid_parentheses.py) | ⬜ |
| 155 | [Min Stack](https://leetcode.com/problems/min-stack/) | Medium | [`02_155_min_stack.py`](./02_155_min_stack.py) | ⬜ |
| 150 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | [`03_150_evaluate_reverse_polish_notation.py`](./03_150_evaluate_reverse_polish_notation.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
