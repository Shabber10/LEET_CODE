# ⚡ Day 010 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Use `collections.defaultdict(list)` keyed by sorted word or 26-char count tuple.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(1) (at most 26 lowercase letters)`

## 3. Interview Q&A (Self-Check)
**Q1. Why is `Counter(s) == Counter(t)` faster than `sorted(s) == sorted(t)`?**
- *Answer:* Counting takes `O(n)` time with no sorting, whereas `sorted()` takes `O(n log n)`.

**Q2. What if strings contain Unicode characters instead of just `a-z`?**
- *Answer:* Space complexity becomes `O(k)` where `k` is the number of unique characters (up to `O(n)`).
