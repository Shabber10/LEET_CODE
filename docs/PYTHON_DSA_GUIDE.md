# 🐍 Python-Specific DSA Guide

Why Python behaves differently from C++/Java in interviews—and how to avoid hidden `O(n²)` traps:

1. **Lists vs. Tuples (`list` vs. `tuple`):**
   - `list` is mutable (cannot be a `dict` key or `set` element).
   - `tuple` is immutable & hashable—use `tuple(counts)` as a `dict` key (e.g., in Group Anagrams).
2. **`dict` and `set` Hashability:**
   - Only immutable/hashable objects (`int`, `str`, `tuple`) can be keys in a `dict` or elements in a `set`.
3. **`collections.Counter` & `defaultdict`:**
   - `Counter(s)` counts frequencies in `O(n)`. `defaultdict(list)` avoids `if k not in d: d[k] = []`.
4. **`collections.deque` vs. `list` for Queues:**
   - Never use `queue.pop(0)` (`O(n)`) in BFS; always use `deque.popleft()` (`O(1)`).
5. **`heapq` (Min-Heap Only):**
   - Python's `heapq` only supports min-heaps. Negate numbers (`-x`) to simulate a max-heap.
6. **`functools.cache` / `lru_cache`:**
   - Turns exponential top-down recursion (`O(2^n)`) into memoized DP (`O(states)`) in one decorator.
7. **String Immutability:**
   - `res += ch` inside a loop is `O(n²)`; accumulate in a `list` and return `"".join(parts)` (`O(n)`).
8. **Shallow vs. Deep Copy & Backtracking:**
   - `res.append(path)` saves a reference! Always use `res.append(path[:])` (shallow copy) or `copy.deepcopy()` for nested lists.
9. **Recursion Limit:**
   - Python defaults to `sys.getrecursionlimit() == 1000`. On deep graphs/trees (`n = 10^5`), prefer iterative DFS/BFS or call `sys.setrecursionlimit(10**6)`.
