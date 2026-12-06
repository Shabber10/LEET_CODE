# Day 27: Binary Tree DFS Basics

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
A **Binary Tree** has a `root` node with `.left` and `.right` children. **DFS (Depth-First Search)** explores as deep as possible using recursion; **BFS (Breadth-First Search)** explores level by level using a `deque`. A **Trie (Prefix Tree)** stores strings character-by-character for fast prefix lookups.

**Today's Focus (Binary Tree DFS Basics):**
> 💡 Think recursively: solve for `node.left` and `node.right`, then combine at `node`.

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
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Easy | [`01_226_invert_binary_tree.py`](./01_226_invert_binary_tree.py) | ⬜ |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | [`02_104_maximum_depth_of_binary_tree.py`](./02_104_maximum_depth_of_binary_tree.py) | ⬜ |
| 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Easy | [`03_543_diameter_of_binary_tree.py`](./03_543_diameter_of_binary_tree.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
