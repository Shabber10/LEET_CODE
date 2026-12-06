"""3. Longest Substring Without Repeating Characters (Medium)"""


def length_of_longest_substring(s: str) -> int:
    """
    Sliding window tracking last seen character indices.
    Time Complexity: O(n)
    Space Complexity: O(min(n, charset))
    """
    last_seen: dict[str, int] = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best
