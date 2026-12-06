# Day 03: Prefix Sums & Running State

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
Arrays store elements side-by-side in memory (`O(1)` index lookup). **Hashing** (`dict` and `set` in Python) converts any key into a memory address so you can check `x in seen` or `counts[x]` in **`O(1)` average time** instead of scanning the whole array (`O(n)`).

**Today's Focus (Prefix Sums & Running State):**
> 💡 Track running prefix/suffix products or running min/max to avoid O(n^2) recomputation.

## 2. When to Use This Pattern
- You need to check if an element already exists or if there are duplicates (`set`).
- You need to count frequencies or group items by a key (`collections.Counter` / `defaultdict`).
- You need `O(1)` lookup for a complement (like `target - num` in Two Sum).

## 3. Reusable Python Template
```python
# Pattern 1: Seen Set (O(n) time, O(n) space)
seen = set()
for x in nums:
    if x in seen:
        return True
    seen.add(x)

# Pattern 2: Frequency Map with Counter / defaultdict
from collections import Counter, defaultdict
freq = Counter(nums)                  # {val: count}
groups = defaultdict(list)            # {key: [items...]}
```

## 4. Common Beginner Mistakes to Avoid
- ⚠️ Using `if x in my_list:` inside a `for` loop — that turns `O(n)` into `O(n^2)`! Use a `set` instead.
- ⚠️ Forgetting that `dict` keys must be immutable (use `tuple(count)` instead of `list` as a dict key).
- ⚠️ Concatenating strings with `s += ch` inside a loop (`O(n^2)`); use `parts.append(ch)` + `''.join(parts)`.

## 5. Today's LeetCode Problems
| # | Problem | Difficulty | File | Status |
|---|---|---|---|---|
| 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | [`01_238_product_of_array_except_self.py`](./01_238_product_of_array_except_self.py) | ⬜ |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | [`02_53_maximum_subarray.py`](./02_53_maximum_subarray.py) | ⬜ |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | [`03_121_best_time_to_buy_and_sell_stock.py`](./03_121_best_time_to_buy_and_sell_stock.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
