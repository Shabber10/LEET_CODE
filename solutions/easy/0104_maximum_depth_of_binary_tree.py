"""104. Maximum Depth of Binary Tree (Easy)"""

from solutions.data_structures.binary_tree import TreeNode


def max_depth(root: TreeNode | None) -> int:
    """
    Return maximum depth of a binary tree.
    Time Complexity: O(n)
    Space Complexity: O(h) recursion stack
    """
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
