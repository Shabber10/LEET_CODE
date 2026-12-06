# Day 57: Hard 2D DP

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
**Dynamic Programming (DP)** is just **Recursion + Caching (Memoization)** so you never solve the same subproblem twice! First write the recursive solution (`dfs(i)`), add `@cache`, and then (optionally) convert it to a bottom-up `dp` loop. **Bit Manipulation** uses `&`, `|`, `^`, `<<`, `>>` for `O(1)` bit-level tricks.

**Today's Focus (Hard 2D DP):**
> 💡 Top-down recursion with `@cache` or `memo = {}` is often cleanest for DAG/interval DP.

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
| 329 | [Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | Hard | [`01_329_longest_increasing_path_in_a_matrix.py`](./01_329_longest_increasing_path_in_a_matrix.py) | ⬜ |
| 115 | [Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) | Hard | [`02_115_distinct_subsequences.py`](./02_115_distinct_subsequences.py) | ⬜ |
| 312 | [Burst Balloons](https://leetcode.com/problems/burst-balloons/) | Hard | [`03_312_burst_balloons.py`](./03_312_burst_balloons.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
