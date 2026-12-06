# Day 59: Bit Manipulation

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
**Dynamic Programming (DP)** is just **Recursion + Caching (Memoization)** so you never solve the same subproblem twice! First write the recursive solution (`dfs(i)`), add `@cache`, and then (optionally) convert it to a bottom-up `dp` loop. **Bit Manipulation** uses `&`, `|`, `^`, `<<`, `>>` for `O(1)` bit-level tricks.

**Today's Focus (Bit Manipulation):**
> 💡 Know XOR (`a ^ a = 0`, `a ^ 0 = a`), `n & (n - 1)` (clears lowest set bit), and shifts `<<`, `>>`.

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
| 136 | [Single Number](https://leetcode.com/problems/single-number/) | Easy | [`01_136_single_number.py`](./01_136_single_number.py) | ⬜ |
| 191 | [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | Easy | [`02_191_number_of_1_bits.py`](./02_191_number_of_1_bits.py) | ⬜ |
| 338 | [Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy | [`03_338_counting_bits.py`](./03_338_counting_bits.py) | ⬜ |
| 268 | [Missing Number](https://leetcode.com/problems/missing-number/) | Easy | [`04_268_missing_number.py`](./04_268_missing_number.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
