# Day 31: Tree Construction & Max Path Sum

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
A **Binary Tree** has a `root` node with `.left` and `.right` children. **DFS (Depth-First Search)** explores as deep as possible using recursion; **BFS (Breadth-First Search)** explores level by level using a `deque`. A **Trie (Prefix Tree)** stores strings character-by-character for fast prefix lookups.

**Today's Focus (Tree Construction & Max Path Sum):**
> 💡 Pass array index bounds `(l, r)` instead of slicing lists to keep tree construction O(n).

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
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | [`01_105_construct_binary_tree_from_preorder_and_inorder_traversal.py`](./01_105_construct_binary_tree_from_preorder_and_inorder_traversal.py) | ⬜ |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | [`02_124_binary_tree_maximum_path_sum.py`](./02_124_binary_tree_maximum_path_sum.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
