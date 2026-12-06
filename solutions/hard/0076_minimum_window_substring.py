"""76. Minimum Window Substring (Hard)"""
from collections import Counter


def min_window(s: str, t: str) -> str:
    """
    Minimum substring of s containing all characters of t.
    Time Complexity: O(len(s) + len(t))
    Space Complexity: O(len(t))
    """
    if not t or not s:
        return ""
    need = Counter(t)
    window: dict[str, int] = {}
    have, total_need = 0, len(need)
    best_len = float("inf")
    best_range = (-1, -1)
    left = 0

    for right, ch in enumerate(s):
        window[ch] = window.get(ch, 0) + 1
        if ch in need and window[ch] == need[ch]:
            have += 1
        while have == total_need:
            if (right - left + 1) < best_len:
                best_len = right - left + 1
                best_range = (left, right)
            left_ch = s[left]
            window[left_ch] -= 1
            if left_ch in need and window[left_ch] < need[left_ch]:
                have -= 1
            left += 1

    l_idx, r_idx = best_range
    return s[l_idx : r_idx + 1] if best_len != float("inf") else ""
