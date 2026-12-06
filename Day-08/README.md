# Day 08: Two Pointers (Opposite Ends)

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
**Two Pointers** uses two index variables (`left` and `right`) moving through a list—either toward each other from both ends, or in the same direction. **Sliding Window** is a special case of Two Pointers for **contiguous subarrays/substrings**: you expand `right` to include new elements and shrink `left` when the window breaks a rule.

**Today's Focus (Two Pointers (Opposite Ends)):**
> 💡 Initialize `l, r = 0, len(arr) - 1` and move inward based on a comparison condition.

## 2. When to Use This Pattern
- The array is **sorted** and you need a pair/triplet summing to a target (Opposite-End Two Pointers).
- The problem asks for the **longest/shortest contiguous subarray or substring** (Sliding Window).
- You need to modify an array **in-place** with `O(1)` extra space (Read/Write pointers).

## 3. Reusable Python Template
```python
# Variable-Size Sliding Window Template (O(n) time)
left = 0
window_state = 0  # or Counter()
best = 0

for right in range(len(nums)):
    window_state += nums[right]          # 1. Expand window

    while window_is_invalid(window_state):
        window_state -= nums[left]       # 2. Shrink from left
        left += 1

    best = max(best, right - left + 1)   # 3. Update answer
```

## 4. Common Beginner Mistakes to Avoid
- ⚠️ Using `if` instead of `while` when shrinking the left pointer in a variable-size sliding window.
- ⚠️ Forgetting to update your window state (sum or character counts) *before* incrementing `left`.
- ⚠️ Off-by-one errors in window length: the size of `[left..right]` is always `right - left + 1`.

## 5. Today's LeetCode Problems
| # | Problem | Difficulty | File | Status |
|---|---|---|---|---|
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | [`01_125_valid_palindrome.py`](./01_125_valid_palindrome.py) | ⬜ |
| 167 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium | [`02_167_two_sum_ii_input_array_is_sorted.py`](./02_167_two_sum_ii_input_array_is_sorted.py) | ⬜ |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | [`03_11_container_with_most_water.py`](./03_11_container_with_most_water.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
