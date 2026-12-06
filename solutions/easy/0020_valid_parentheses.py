"""20. Valid Parentheses (Easy)"""


def is_valid(s: str) -> bool:
    """
    Validate balanced brackets (), {}, [].
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack
