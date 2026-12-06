"""49. Group Anagrams (Medium)"""
from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    """
    Group anagrams together using 26-letter frequency tuples as keys.
    Time Complexity: O(n * k)
    Space Complexity: O(n * k)
    """
    groups: dict[tuple[int, ...], list[str]] = defaultdict(list)
    for word in strs:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())
