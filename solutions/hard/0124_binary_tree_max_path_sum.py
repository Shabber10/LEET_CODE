"""124. Binary Tree Maximum Path Sum (Hard)"""

from solutions.data_structures.binary_tree import TreeNode


def max_path_sum(root: TreeNode | None) -> int:
    """
    Find maximum path sum between any two nodes in a binary tree.
    Time Complexity: O(n)
    Space Complexity: O(h) recursion stack
    """
    best = float("-inf")

    def dfs(node: TreeNode | None) -> int:
        nonlocal best
        if not node:
            return 0
        left_gain = max(dfs(node.left), 0)
        right_gain = max(dfs(node.right), 0)
        best = max(best, node.val + left_gain + right_gain)
        return node.val + max(left_gain, right_gain)

    dfs(root)
    return int(best)
