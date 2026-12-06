# Day 16: Hard Stack & Recursion-to-Stack

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
A **Stack** is Last-In, First-Out (LIFO)—like a stack of plates (`append` / `pop` on a Python `list`). A **Monotonic Stack** keeps elements in sorted order by popping anything that violates the order. **Binary Search** cuts a sorted search space in half every step (`O(log n)` time instead of `O(n)`).

**Today's Focus (Hard Stack & Recursion-to-Stack):**
> 💡 For histogram problems, store `(index, height)` pairs on the stack and pop when height drops.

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
| 84 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard | [`01_84_largest_rectangle_in_histogram.py`](./01_84_largest_rectangle_in_histogram.py) | ⬜ |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | [`02_22_generate_parentheses.py`](./02_22_generate_parentheses.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
