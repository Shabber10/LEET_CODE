# Day 06: Strings & Sequence Hashing

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
Arrays store elements side-by-side in memory (`O(1)` index lookup). **Hashing** (`dict` and `set` in Python) converts any key into a memory address so you can check `x in seen` or `counts[x]` in **`O(1)` average time** instead of scanning the whole array (`O(n)`).

**Today's Focus (Strings & Sequence Hashing):**
> 💡 Strings are immutable in Python; build strings with a `list` and `''.join(parts)` at the end.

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
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy | [`01_14_longest_common_prefix.py`](./01_14_longest_common_prefix.py) | ⬜ |
| 151 | [Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string/) | Medium | [`02_151_reverse_words_in_a_string.py`](./02_151_reverse_words_in_a_string.py) | ⬜ |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | [`03_128_longest_consecutive_sequence.py`](./03_128_longest_consecutive_sequence.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
