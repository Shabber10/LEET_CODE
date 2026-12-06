# Day 33: Tries (Prefix Trees)

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
A **Binary Tree** has a `root` node with `.left` and `.right` children. **DFS (Depth-First Search)** explores as deep as possible using recursion; **BFS (Breadth-First Search)** explores level by level using a `deque`. A **Trie (Prefix Tree)** stores strings character-by-character for fast prefix lookups.

**Today's Focus (Tries (Prefix Trees)):**
> 💡 Represent each TrieNode with `children = {}` and `is_end = False`.

## 2. When to Use This Pattern
- Computing height, diameter, path sums, or validating BST properties → **DFS (Recursion)**.
- Level-order traversal, right-side view, or shortest path in an unweighted tree → **BFS (`deque`)**.
- Autocomplete, prefix matching, or word dictionaries → **Trie**.

## 3. Reusable Python Template
```python
# Tree DFS & BFS Templates
from collections import deque

def dfs(root):
    if not root:
        return 0
    return 1 + max(dfs(root.left), dfs(root.right))

def bfs(root):
    if not root:
        return []
    q, res = deque([root]), []
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        res.append(level)
    return res
```

## 4. Common Beginner Mistakes to Avoid
- ⚠️ Forgetting the null base case (`if not root: return ...`).
- ⚠️ Using `list.pop(0)` instead of `collections.deque.popleft()` in BFS (`O(n)` vs `O(1)`).
- ⚠️ In BST validation, only checking `node.left.val < node.val` instead of passing `(low, high)` bounds down!

## 5. Today's LeetCode Problems
| # | Problem | Difficulty | File | Status |
|---|---|---|---|---|
| 208 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium | [`01_208_implement_trie_prefix_tree.py`](./01_208_implement_trie_prefix_tree.py) | ⬜ |
| 211 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | [`02_211_design_add_and_search_words_data_structure.py`](./02_211_design_add_and_search_words_data_structure.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
