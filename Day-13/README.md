# Day 13: Phase 2 Review

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
**Two Pointers** uses two index variables (`left` and `right`) moving through a list—either toward each other from both ends, or in the same direction. **Sliding Window** is a special case of Two Pointers for **contiguous subarrays/substrings**: you expand `right` to include new elements and shrink `left` when the window breaks a rule.

**Today's Focus (Phase 2 Review):**
> 💡 Re-check when to use Two Pointers (sorted/pair) vs Sliding Window (contiguous subarray/substring).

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
| 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | [`01_26_remove_duplicates_from_sorted_array.py`](./01_26_remove_duplicates_from_sorted_array.py) | ⬜ |
| 209 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium | [`02_209_minimum_size_subarray_sum.py`](./02_209_minimum_size_subarray_sum.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
