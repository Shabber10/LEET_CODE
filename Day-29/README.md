# Day 29: Binary Tree BFS (Level Order)

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
A **Binary Tree** has a `root` node with `.left` and `.right` children. **DFS (Depth-First Search)** explores as deep as possible using recursion; **BFS (Breadth-First Search)** explores level by level using a `deque`. A **Trie (Prefix Tree)** stores strings character-by-character for fast prefix lookups.

**Today's Focus (Binary Tree BFS (Level Order)):**
> 💡 Use `collections.deque([root])` and loop `for _ in range(len(q)):` to process one level at a time.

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
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium | [`01_102_binary_tree_level_order_traversal.py`](./01_102_binary_tree_level_order_traversal.py) | ⬜ |
| 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | [`02_199_binary_tree_right_side_view.py`](./02_199_binary_tree_right_side_view.py) | ⬜ |
| 1448 | [Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | Medium | [`03_1448_count_good_nodes_in_binary_tree.py`](./03_1448_count_good_nodes_in_binary_tree.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
