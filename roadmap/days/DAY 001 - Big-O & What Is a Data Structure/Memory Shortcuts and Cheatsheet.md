# ⚡ Day 001 Memory Shortcuts & Cheatsheet

## 1. Python `set` Quick Reference
```python
seen = set()        # Empty set (NOTE: {} creates an empty dict, NOT a set!)
seen.add(5)         # Add element -> O(1) avg
5 in seen           # Check existence -> O(1) avg
len(seen)           # Number of unique items -> O(1)
```

## 2. Complexity Rules of Thumb
| Pattern in Your Code | Typical Time Complexity |
|---|---|
| `arr[0]`, `x in my_set`, `d[key]` | `O(1)` |
| Single `for` loop over `n` items | `O(n)` |
| `arr.sort()` or `sorted(arr)` | `O(n log n)` |
| Nested `for` loop, OR `x in my_list` inside a `for` loop | `O(n²)` |

## 3. Quick Self-Check (Answer Without Looking!)
1. Why does `seen = {}` cause an error if you call `seen.add(1)`?
   - *Answer:* `{}` is an empty `dict`. Always use `set()` for an empty set.
2. Why is `len(set(nums)) < len(nums)` slightly slower in the best case than the `for` loop?
   - *Answer:* `set(nums)` always reads the entire list, while the `for` loop returns `True` immediately on the first duplicate.
