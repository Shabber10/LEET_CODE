# Day 53: 1D DP (Coin Change & Word Break)

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
**Dynamic Programming (DP)** is just **Recursion + Caching (Memoization)** so you never solve the same subproblem twice! First write the recursive solution (`dfs(i)`), add `@cache`, and then (optionally) convert it to a bottom-up `dp` loop. **Bit Manipulation** uses `&`, `|`, `^`, `<<`, `>>` for `O(1)` bit-level tricks.

**Today's Focus (1D DP (Coin Change & Word Break)):**
> 💡 Initialize `dp = [float('inf')] * (amount + 1)` with `dp[0] = 0` for min-count problems.

## 2. When to Use This Pattern
- The problem asks for **min/max cost**, **number of ways**, or **can we reach target?** with overlapping choices → **DP**.
- Finding a single unique number among duplicates, counting 1-bits, or missing numbers → **Bit Manipulation (XOR)**.

## 3. Reusable Python Template
```python
# Top-Down DP (Memoization) Template — Easiest for Beginners!
from functools import cache

@cache
def dp(i):
    if i >= len(nums):          # Base case
        return 0
    skip = dp(i + 1)            # Choice 1: skip
    take = nums[i] + dp(i + 2)  # Choice 2: take
    return max(skip, take)
```

## 4. Common Beginner Mistakes to Avoid
- ⚠️ Trying to jump straight to a 2D `dp[i][j]` table before understanding the recursive relation!
- ⚠️ Forgetting base cases (`i == len(nums)` or `amount == 0`) or initializing `dp` with `0` when you need `float('inf')`.
- ⚠️ In 0/1 Knapsack (each item used once), iterating `amount` forward instead of backward in 1D DP.

## 5. Today's LeetCode Problems
| # | Problem | Difficulty | File | Status |
|---|---|---|---|---|
| 322 | [Coin Change](https://leetcode.com/problems/coin-change/) | Medium | [`01_322_coin_change.py`](./01_322_coin_change.py) | ⬜ |
| 152 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Medium | [`02_152_maximum_product_subarray.py`](./02_152_maximum_product_subarray.py) | ⬜ |
| 139 | [Word Break](https://leetcode.com/problems/word-break/) | Medium | [`03_139_word_break.py`](./03_139_word_break.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
