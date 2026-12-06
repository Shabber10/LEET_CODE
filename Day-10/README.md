# Day 10: Fixed-Size Sliding Window

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
**Two Pointers** uses two index variables (`left` and `right`) moving through a list—either toward each other from both ends, or in the same direction. **Sliding Window** is a special case of Two Pointers for **contiguous subarrays/substrings**: you expand `right` to include new elements and shrink `left` when the window breaks a rule.

**Today's Focus (Fixed-Size Sliding Window):**
> 💡 Maintain a window of size `k`: add `nums[r]`, and when `r - l + 1 == k`, update answer and remove `nums[l]`.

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
| 643 | [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) | Easy | [`01_643_maximum_average_subarray_i.py`](./01_643_maximum_average_subarray_i.py) | ⬜ |
| 1343 | [Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold](https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/) | Medium | [`02_1343_number_of_sub_arrays_of_size_k_and_average_greater_than_or_equal_to_threshold.py`](./02_1343_number_of_sub_arrays_of_size_k_and_average_greater_than_or_equal_to_threshold.py) | ⬜ |
| 567 | [Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Medium | [`03_567_permutation_in_string.py`](./03_567_permutation_in_string.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
