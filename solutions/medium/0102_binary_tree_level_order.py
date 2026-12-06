"""102. Binary Tree Level Order Traversal (Medium)"""
from collections import deque

from solutions.data_structures.binary_tree import TreeNode


def level_order(root: TreeNode | None) -> list[list[int]]:
    """
    BFS level-order traversal of a binary tree.
    Time Complexity: O(n)
    Space Complexity: O(w) max tree width
    """
    if not root:
        return []
    q: deque[TreeNode] = deque([root])
    res: list[list[int]] = []
    while q:
        level: list[int] = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        res.append(level)
    return res
