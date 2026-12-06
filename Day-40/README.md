# Day 40: Backtracking (Grid & String Partitioning)

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
A **Heap (Priority Queue)** lets you always grab the smallest (or largest) item in `O(1)` and insert/remove in `O(log n)`. **Backtracking** explores all possible choices (subsets, permutations, paths) by making a choice, recursing, and **undoing** the choice (`path.pop()`).

**Today's Focus (Backtracking (Grid & String Partitioning)):**
> 💡 Mark grid cells visited temporarily (`board[r][c] = '#'`) and restore them after DFS.

## 2. When to Use This Pattern
- Finding the **Kth largest/smallest**, top K items, or scheduling by priority → **Heap (`heapq`)**.
- Generating **all subsets, combinations, permutations**, or solving N-Queens/Word Search → **Backtracking**.

## 3. Reusable Python Template
```python
# Backtracking Template
def backtrack(start, path):
    res.append(path[:])                  # Save a COPY of current path
    for i in range(start, len(nums)):
        path.append(nums[i])             # 1. Choose
        backtrack(i + 1, path)           # 2. Explore
        path.pop()                       # 3. Undo (Backtrack)
```

## 4. Common Beginner Mistakes to Avoid
- ⚠️ Forgetting Python's `heapq` is a **min-heap** only (negate values `-x` to simulate a max-heap).
- ⚠️ Appending `path` directly in backtracking instead of `path[:]` (copying it)—otherwise all results become empty `[]`!
- ⚠️ Forgetting to undo state (`path.pop()`) after the recursive call returns.

## 5. Today's LeetCode Problems
| # | Problem | Difficulty | File | Status |
|---|---|---|---|---|
| 79 | [Word Search](https://leetcode.com/problems/word-search/) | Medium | [`01_79_word_search.py`](./01_79_word_search.py) | ⬜ |
| 131 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | Medium | [`02_131_palindrome_partitioning.py`](./02_131_palindrome_partitioning.py) | ⬜ |
| 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Medium | [`03_17_letter_combinations_of_a_phone_number.py`](./03_17_letter_combinations_of_a_phone_number.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
