"""242. Valid Anagram (Easy)"""
from collections import Counter


def is_anagram(s: str, t: str) -> bool:
    """
    Return True if t is an anagram of s.
    Time Complexity: O(n)
    Space Complexity: O(1) for fixed alphabet (O(k) general)
    """
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)
