# 🎤 Technical Interview Preparation Guide

## 1. Timed Practice Targets
- **Easy:** 15–20 minutes (explain approach + code + test edge cases)
- **Medium:** 25–35 minutes (brute force -> bottleneck -> optimal -> dry run)
- **Hard:** 40–50 minutes (break into subproblems, prove invariant, optimize space/time)

## 2. The 5-Step Interview Communication Script
1. **Clarify Constraints:** *"Can the array be empty? Are numbers negative? Can there be duplicates? What is `n`?"*
2. **State Brute Force First:** *"The naive way is nested loops in `O(n²)` time and `O(1)` space."*
3. **Explain the Optimization:** *"To remove the inner scan, I can trade `O(n)` space for a hash map to get `O(n)` time."*
4. **Dry Run Before Coding:** Walk through 1 small example on paper/whiteboard.
5. **Test Edge Cases After Coding:** Empty input, single element, all duplicates, sorted/reverse-sorted.
