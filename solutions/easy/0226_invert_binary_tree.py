"""226. Invert Binary Tree (Easy)"""

from solutions.data_structures.binary_tree import TreeNode


def invert_tree(root: TreeNode | None) -> TreeNode | None:
    """
    Mirror a binary tree in-place.
    Time Complexity: O(n)
    Space Complexity: O(h) recursion stack
    """
    if not root:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
