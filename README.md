<div align="center">
  <h1>🐍 Python DSA & LeetCode Mastery</h1>
  <p><strong>A structured Python DSA learning roadmap with explanations, executable solutions, tests, and interview preparation.</strong></p>

  [![Python DSA Tests](https://github.com/Shabber10/LEET_CODE/actions/workflows/python-tests.yml/badge.svg)](https://github.com/Shabber10/LEET_CODE/actions/workflows/python-tests.yml)
  [![GitHub stars](https://img.shields.io/github/stars/Shabber10/LEET_CODE?style=flat-square&color=f59e0b)](https://github.com/Shabber10/LEET_CODE/stargazers)
  [![GitHub forks](https://img.shields.io/github/forks/Shabber10/LEET_CODE?style=flat-square&color=3b82f6)](https://github.com/Shabber10/LEET_CODE/network/members)
  [![Python](https://img.shields.io/badge/Python-3.11%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
  [![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](./LICENSE)

  <br/>
  <img src="./assets/social-preview.png" alt="Python DSA & LeetCode Mastery Banner" width="820"/>
</div>

---

## ✨ Why This Repository?

Most LeetCode repos are just folders of uncommented answers. **LEET_CODE** is built for **learning, retention, and technical interviews**:
- **Gradual Beginner Pacing:** Starts at **1 problem/day** (Days 001–014) with real-world analogies and dry-run tables, then scales into a full **180-day curriculum**.
- **Executable & Tested Python:** Every solution in `solutions/` has type hints, complexity docstrings, and automated `pytest` + `ruff` verification in CI.
- **Reusable Data Structures:** Clean implementations from scratch (`LinkedList`, `Stack`, `Queue`, `BinaryTree`, `Trie`, `UnionFind`, `MinHeap`) in [`solutions/data_structures/`](./solutions/data_structures).
- **Revision & Interview System:** Includes a spaced-repetition log (`R1`–`R5`), mistake journal, and 5-step interview communication guide.

---

## 🧭 Quick Navigation

| Section | What You'll Find | Link |
|---|---|---|
| **Start Here** | Big-O basics, Python `list`/`dict`/`set` internals, 4-step method | [BASICS_START_HERE.md](./BASICS_START_HERE.md) |
| **Pattern Index** | Jump to problems by pattern (Sliding Window, Two Pointers, DP, Graphs…) | [docs/PATTERN_CHEATSHEET.md](./docs/PATTERN_CHEATSHEET.md) |
| **Executable Solutions** | Tested Python solutions (`easy/`, `medium/`, `hard/`) + DS library | [solutions/](./solutions) |
| **Test Suite** | Unit & edge-case tests powered by `pytest` | [tests/](./tests) |
| **Progress & Revision** | Honest status tracker, mistake journal, R1–R5 spaced repetition | [progress/PROGRESS.md](./progress/PROGRESS.md) |
| **Interview Guide** | Timed targets & communication script | [docs/INTERVIEW_GUIDE.md](./docs/INTERVIEW_GUIDE.md) |

---

## 📖 Sample Lesson: `1. Two Sum` (Brute Force → Hash Map)

> From **[DAY 003](./roadmap/days/DAY%20003%20-%20Hash%20Maps%20%26%20The%20Complement%20Pattern/README.md)** and [`solutions/easy/0001_two_sum.py`](./solutions/easy/0001_two_sum.py):

| Approach | Time | Space | Idea |
|---|---|---|---|
| **Brute Force** | `O(n²)` | `O(1)` | Nested loops checking every pair `(i, j)` |
| **Hash Map (Optimal)** | `O(n)` avg | `O(n)` | Store `{value: index}`; check if `target - num` is already seen |

**Dry Run (`nums = [2, 7, 11, 15]`, `target = 9`):**
| Step | `num` | `complement = 9 - num` | `seen` dict | Action |
|---|---|---|---|---|
| 1 | `2` | `7` | `{2: 0}` | Store `2` |
| 2 | `7` | `2` | `{2: 0}` | Found `2` at index `0` → return `[0, 1]` |

```python
def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for idx, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], idx]
        seen[num] = idx
    return []
```

---

## 🧪 Run Tests & Checks Locally

```bash
pip install -r requirements-dev.txt
pytest -q
ruff check .
python scripts/validate_solutions.py
```

---

## 🤝 Contribute & Support

- Want to add a missing Python solution, edge-case test, or diagram? Check **[CONTRIBUTING.md](./CONTRIBUTING.md)** and our `good first issue` tickets!
- Released under the **[MIT License](./LICENSE)** (see **[CHANGELOG.md](./CHANGELOG.md)**).
- ⭐ **If this roadmap or test suite helped you learn Python DSA, consider starring the repo so other learners can find it!**

---

## 🎯 Part 1: 60-Day Core Interview Roadmap

### Phase 1: Absolute Beginner Foundations (1 Problem/Day) · *Month 1 (Weeks 1–2)*
| Day | Topic | Problems | Status |
|---|---|---|---|
| [DAY 001](./roadmap/days/DAY%20001%20-%20Big-O%20&%20What%20Is%20a%20Data%20Structure/README.md) | Big-O & What Is a Data Structure | [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | ⬜ |
| [DAY 002](./roadmap/days/DAY%20002%20-%20Strings%20&%20Character%20Counting%20with%20Dict/README.md) | Strings & Character Counting with Dict | [242. Valid Anagram](https://leetcode.com/problems/valid-anagram/) | ⬜ |
| [DAY 003](./roadmap/days/DAY%20003%20-%20Hash%20Maps%20&%20The%20Complement%20Pattern/README.md) | Hash Maps & The Complement Pattern | [1. Two Sum](https://leetcode.com/problems/two-sum/) | ⬜ |
| [DAY 004](./roadmap/days/DAY%20004%20-%20Array%20Traversal%20&%20Running%20Minimum/README.md) | Array Traversal & Running Minimum | [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | ⬜ |
| [DAY 005](./roadmap/days/DAY%20005%20-%20In-Place%20Array%20Pointers/README.md) | In-Place Array Pointers | [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/) | ⬜ |
| [DAY 006](./roadmap/days/DAY%20006%20-%20Boyer-Moore%20Voting%20&%20Frequency%20Basics/README.md) | Boyer-Moore Voting & Frequency Basics | [169. Majority Element](https://leetcode.com/problems/majority-element/) | ⬜ |
| [DAY 007](./roadmap/days/DAY%20007%20-%20Week%201%20Review%20&%20Prefix%20Basics/README.md) | Week 1 Review & Prefix Basics | [14. Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | ⬜ |
| [DAY 008](./roadmap/days/DAY%20008%20-%20Two%20Pointers%20From%20Both%20Ends/README.md) | Two Pointers From Both Ends | [125. Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | ⬜ |
| [DAY 009](./roadmap/days/DAY%20009%20-%20Two%20Pointers%20on%20Sorted%20Arrays/README.md) | Two Pointers on Sorted Arrays | [167. Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | ⬜ |
| [DAY 010](./roadmap/days/DAY%20010%20-%20Grouping%20with%20Hash%20Maps/README.md) | Grouping with Hash Maps | [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) | ⬜ |
| [DAY 011](./roadmap/days/DAY%20011%20-%20Prefix%20&%20Suffix%20Products/README.md) | Prefix & Suffix Products | [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | ⬜ |
| [DAY 012](./roadmap/days/DAY%20012%20-%20Kadane's%20Algorithm%20(Max%20Subarray)/README.md) | Kadane's Algorithm (Max Subarray) | [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | ⬜ |
| [DAY 013](./roadmap/days/DAY%20013%20-%20Sorting%20&%20Merging%20Intervals/README.md) | Sorting & Merging Intervals | [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/) | ⬜ |
| [DAY 014](./roadmap/days/DAY%20014%20-%20Phase%201%20Review%20&%20Set%20Sequences/README.md) | Phase 1 Review & Set Sequences | [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | ⬜ |

### Phase 2: Core Linear Patterns — Window, Stack & Search · *Month 1 (Weeks 3–4)*
| Day | Topic | Problems | Status |
|---|---|---|---|
| [DAY 015](./roadmap/days/DAY%20015%20-%20Fixed-Size%20Sliding%20Window/README.md) | Fixed-Size Sliding Window | [643. Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) | ⬜ |
| [DAY 016](./roadmap/days/DAY%20016%20-%20Variable%20Sliding%20Window%20(Substrings)/README.md) | Variable Sliding Window (Substrings) | [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | ⬜ |
| [DAY 017](./roadmap/days/DAY%20017%20-%20Sliding%20Window%20with%20Frequency%20Cap/README.md) | Sliding Window with Frequency Cap | [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | ⬜ |
| [DAY 018](./roadmap/days/DAY%20018%20-%20Two%20Pointers%20(Container%20&%203Sum)/README.md) | Two Pointers (Container & 3Sum) | [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/), [15. 3Sum](https://leetcode.com/problems/3sum/) | ⬜ |
| [DAY 019](./roadmap/days/DAY%20019%20-%20Stack%20Basics%20(LIFO)/README.md) | Stack Basics (LIFO) | [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/), [155. Min Stack](https://leetcode.com/problems/min-stack/) | ⬜ |
| [DAY 020](./roadmap/days/DAY%20020%20-%20Stack%20Expression%20Evaluation/README.md) | Stack Expression Evaluation | [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | ⬜ |
| [DAY 021](./roadmap/days/DAY%20021%20-%20Monotonic%20Stack/README.md) | Monotonic Stack | [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | ⬜ |
| [DAY 022](./roadmap/days/DAY%20022%20-%20Binary%20Search%20Basics/README.md) | Binary Search Basics | [704. Binary Search](https://leetcode.com/problems/binary-search/), [35. Search Insert Position](https://leetcode.com/problems/search-insert-position/) | ⬜ |
| [DAY 023](./roadmap/days/DAY%20023%20-%20Binary%20Search%20on%202D%20Matrix/README.md) | Binary Search on 2D Matrix | [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | ⬜ |
| [DAY 024](./roadmap/days/DAY%20024%20-%20Binary%20Search%20on%20Rotated%20Arrays/README.md) | Binary Search on Rotated Arrays | [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/), [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | ⬜ |
| [DAY 025](./roadmap/days/DAY%20025%20-%20Binary%20Search%20on%20Answer%20Space/README.md) | Binary Search on Answer Space | [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | ⬜ |
| [DAY 026](./roadmap/days/DAY%20026%20-%20Linked%20List%20Fundamentals/README.md) | Linked List Fundamentals | [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/), [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | ⬜ |
| [DAY 027](./roadmap/days/DAY%20027%20-%20Fast%20&%20Slow%20Pointers%20(Cycles)/README.md) | Fast & Slow Pointers (Cycles) | [141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/), [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | ⬜ |
| [DAY 028](./roadmap/days/DAY%20028%20-%20Linked%20List%20Reordering%20&%20Math/README.md) | Linked List Reordering & Math | [143. Reorder List](https://leetcode.com/problems/reorder-list/), [2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | ⬜ |
| [DAY 029](./roadmap/days/DAY%20029%20-%20Recursion%20Basics/README.md) | Recursion Basics | [70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/), [50. Pow(x, n)](https://leetcode.com/problems/powx-n/) | ⬜ |
| [DAY 030](./roadmap/days/DAY%20030%20-%20Phase%202%20Review/README.md) | Phase 2 Review | [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/), [234. Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) | ⬜ |

### Phase 3: Trees, Heaps & Core Interview Mastery · *Month 2*
| Day | Topic | Problems | Status |
|---|---|---|---|
| [DAY 031](./roadmap/days/DAY%20031%20-%20Binary%20Tree%20DFS%20Basics/README.md) | Binary Tree DFS Basics | [226. Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/), [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | ⬜ |
| [DAY 032](./roadmap/days/DAY%20032%20-%20Tree%20Diameter%20&%20Balance/README.md) | Tree Diameter & Balance | [543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/), [110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | ⬜ |
| [DAY 033](./roadmap/days/DAY%20033%20-%20Tree%20Comparison%20&%20Subtrees/README.md) | Tree Comparison & Subtrees | [100. Same Tree](https://leetcode.com/problems/same-tree/), [572. Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) | ⬜ |
| [DAY 034](./roadmap/days/DAY%20034%20-%20Binary%20Tree%20BFS%20(Level%20Order)/README.md) | Binary Tree BFS (Level Order) | [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/), [199. Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | ⬜ |
| [DAY 035](./roadmap/days/DAY%20035%20-%20Binary%20Search%20Trees%20(BST)/README.md) | Binary Search Trees (BST) | [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/), [235. Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | ⬜ |
| [DAY 036](./roadmap/days/DAY%20036%20-%20BST%20Kth%20Smallest%20&%20Good%20Nodes/README.md) | BST Kth Smallest & Good Nodes | [230. Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/), [1448. Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | ⬜ |
| [DAY 037](./roadmap/days/DAY%20037%20-%20Heaps%20%20Priority%20Queue%20(`heapq`)/README.md) | Heaps / Priority Queue (`heapq`) | [703. Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/), [1046. Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | ⬜ |
| [DAY 038](./roadmap/days/DAY%20038%20-%20Top-K%20with%20Heaps/README.md) | Top-K with Heaps | [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/), [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | ⬜ |
| [DAY 039](./roadmap/days/DAY%20039%20-%20Backtracking%20(Subsets)/README.md) | Backtracking (Subsets) | [78. Subsets](https://leetcode.com/problems/subsets/), [90. Subsets II](https://leetcode.com/problems/subsets-ii/) | ⬜ |
| [DAY 040](./roadmap/days/DAY%20040%20-%20Backtracking%20(Combinations)/README.md) | Backtracking (Combinations) | [39. Combination Sum](https://leetcode.com/problems/combination-sum/), [77. Combinations](https://leetcode.com/problems/combinations/) | ⬜ |
| [DAY 041](./roadmap/days/DAY%20041%20-%20Backtracking%20(Permutations%20&%20Phone)/README.md) | Backtracking (Permutations & Phone) | [46. Permutations](https://leetcode.com/problems/permutations/), [17. Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | ⬜ |
| [DAY 042](./roadmap/days/DAY%20042%20-%20Backtracking%20on%20Grids/README.md) | Backtracking on Grids | [79. Word Search](https://leetcode.com/problems/word-search/) | ⬜ |
| [DAY 043](./roadmap/days/DAY%20043%20-%20Graph%20DFS%20on%20Grids/README.md) | Graph DFS on Grids | [200. Number of Islands](https://leetcode.com/problems/number-of-islands/), [695. Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | ⬜ |
| [DAY 044](./roadmap/days/DAY%20044%20-%20Graph%20Cloning%20&%20Multi-Source%20BFS/README.md) | Graph Cloning & Multi-Source BFS | [133. Clone Graph](https://leetcode.com/problems/clone-graph/), [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | ⬜ |
| [DAY 045](./roadmap/days/DAY%20045%20-%20Border%20DFS%20&%20Water%20Flow/README.md) | Border DFS & Water Flow | [417. Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/), [130. Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | ⬜ |
| [DAY 046](./roadmap/days/DAY%20046%20-%20Topological%20Sort%20(Course%20Schedule)/README.md) | Topological Sort (Course Schedule) | [207. Course Schedule](https://leetcode.com/problems/course-schedule/), [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | ⬜ |
| [DAY 047](./roadmap/days/DAY%20047%20-%20Greedy%20Algorithms%20I/README.md) | Greedy Algorithms I | [55. Jump Game](https://leetcode.com/problems/jump-game/), [45. Jump Game II](https://leetcode.com/problems/jump-game-ii/) | ⬜ |
| [DAY 048](./roadmap/days/DAY%20048%20-%20Greedy%20Algorithms%20II/README.md) | Greedy Algorithms II | [134. Gas Station](https://leetcode.com/problems/gas-station/), [763. Partition Labels](https://leetcode.com/problems/partition-labels/) | ⬜ |
| [DAY 049](./roadmap/days/DAY%20049%20-%201D%20Dynamic%20Programming%20(Stairs%20&%20Robber)/README.md) | 1D Dynamic Programming (Stairs & Robber) | [746. Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/), [198. House Robber](https://leetcode.com/problems/house-robber/) | ⬜ |
| [DAY 050](./roadmap/days/DAY%20050%20-%201D%20DP%20(Circular%20&%20Palindromes)/README.md) | 1D DP (Circular & Palindromes) | [213. House Robber II](https://leetcode.com/problems/house-robber-ii/), [5. Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | ⬜ |
| [DAY 051](./roadmap/days/DAY%20051%20-%201D%20DP%20(Coin%20Change)/README.md) | 1D DP (Coin Change) | [322. Coin Change](https://leetcode.com/problems/coin-change/), [139. Word Break](https://leetcode.com/problems/word-break/) | ⬜ |
| [DAY 052](./roadmap/days/DAY%20052%20-%201D%20DP%20(Subsequences)/README.md) | 1D DP (Subsequences) | [300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/), [152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | ⬜ |
| [DAY 053](./roadmap/days/DAY%20053%20-%202D%20DP%20(Grids)/README.md) | 2D DP (Grids) | [62. Unique Paths](https://leetcode.com/problems/unique-paths/), [64. Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | ⬜ |
| [DAY 054](./roadmap/days/DAY%20054%20-%202D%20DP%20(Longest%20Common%20Subsequence)/README.md) | 2D DP (Longest Common Subsequence) | [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | ⬜ |
| [DAY 055](./roadmap/days/DAY%20055%20-%20Bit%20Manipulation%20Basics/README.md) | Bit Manipulation Basics | [136. Single Number](https://leetcode.com/problems/single-number/), [191. Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | ⬜ |
| [DAY 056](./roadmap/days/DAY%20056%20-%20Bit%20Manipulation%20II/README.md) | Bit Manipulation II | [338. Counting Bits](https://leetcode.com/problems/counting-bits/), [268. Missing Number](https://leetcode.com/problems/missing-number/) | ⬜ |
| [DAY 057](./roadmap/days/DAY%20057%20-%20Design%20(LRU%20Cache)/README.md) | Design (LRU Cache) | [146. LRU Cache](https://leetcode.com/problems/lru-cache/) | ⬜ |
| [DAY 058](./roadmap/days/DAY%20058%20-%20Matrix%20&%20Math%20Essentials/README.md) | Matrix & Math Essentials | [73. Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/), [48. Rotate Image](https://leetcode.com/problems/rotate-image/) | ⬜ |
| [DAY 059](./roadmap/days/DAY%20059%20-%20Interval%20Mastery/README.md) | Interval Mastery | [57. Insert Interval](https://leetcode.com/problems/insert-interval/), [435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | ⬜ |
| [DAY 060](./roadmap/days/DAY%20060%20-%2060-Day%20Interview%20Milestone%20Review/README.md) | 60-Day Interview Milestone Review | [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/), [236. Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | ⬜ |

---

## 🚀 Part 2: Extended 1-Year Mastery (Days 61–180)
> Take these at a sustainable human pace (3–4 sessions/week across Months 3–12). Every new topic is paired with a spaced-repetition review day.

### Phase 4: Extended Mastery I — Tries, Union-Find & Shortest Paths · *Months 3–4*
| Day | Topic | Problems | Status |
|---|---|---|---|
| [DAY 061](./roadmap/days/DAY%20061%20-%20Trie%20Implementation/README.md) | Trie Implementation | [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | ⬜ |
| [DAY 062](./roadmap/days/DAY%20062%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Trie%20Implementation)/README.md) | Spaced Repetition & Deep Review (Trie Implementation) | [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | ⬜ |
| [DAY 063](./roadmap/days/DAY%20063%20-%20Trie%20with%20Wildcard%20Search/README.md) | Trie with Wildcard Search | [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | ⬜ |
| [DAY 064](./roadmap/days/DAY%20064%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Trie%20with%20Wildcard%20Search)/README.md) | Spaced Repetition & Deep Review (Trie with Wildcard Search) | [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | ⬜ |
| [DAY 065](./roadmap/days/DAY%20065%20-%20Union-Find%20(Disjoint%20Set)/README.md) | Union-Find (Disjoint Set) | [684. Redundant Connection](https://leetcode.com/problems/redundant-connection/) | ⬜ |
| [DAY 066](./roadmap/days/DAY%20066%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Union-Find%20(Disjoint%20Set))/README.md) | Spaced Repetition & Deep Review (Union-Find (Disjoint Set)) | [684. Redundant Connection](https://leetcode.com/problems/redundant-connection/) | ⬜ |
| [DAY 067](./roadmap/days/DAY%20067%20-%20Connected%20Components%20with%20DSU/README.md) | Connected Components with DSU | [547. Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | ⬜ |
| [DAY 068](./roadmap/days/DAY%20068%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Connected%20Components%20with%20DSU)/README.md) | Spaced Repetition & Deep Review (Connected Components with DSU) | [547. Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | ⬜ |
| [DAY 069](./roadmap/days/DAY%20069%20-%20Dijkstra's%20Shortest%20Path/README.md) | Dijkstra's Shortest Path | [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/) | ⬜ |
| [DAY 070](./roadmap/days/DAY%20070%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Dijkstra's%20Shortest%20Path)/README.md) | Spaced Repetition & Deep Review (Dijkstra's Shortest Path) | [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/) | ⬜ |
| [DAY 071](./roadmap/days/DAY%20071%20-%20Bellman-Ford%20%20K-Stops/README.md) | Bellman-Ford / K-Stops | [787. Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | ⬜ |
| [DAY 072](./roadmap/days/DAY%20072%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Bellman-Ford%20%20K-Stops)/README.md) | Spaced Repetition & Deep Review (Bellman-Ford / K-Stops) | [787. Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | ⬜ |
| [DAY 073](./roadmap/days/DAY%20073%20-%20Minimum%20Spanning%20Tree%20(Prim's)/README.md) | Minimum Spanning Tree (Prim's) | [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | ⬜ |
| [DAY 074](./roadmap/days/DAY%20074%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Minimum%20Spanning%20Tree%20(Prim's))/README.md) | Spaced Repetition & Deep Review (Minimum Spanning Tree (Prim's)) | [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | ⬜ |
| [DAY 075](./roadmap/days/DAY%20075%20-%20Tree%20Construction%20(Pre%20+%20Inorder)/README.md) | Tree Construction (Pre + Inorder) | [105. Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | ⬜ |
| [DAY 076](./roadmap/days/DAY%20076%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Tree%20Construction%20(Pre%20+%20Inorder))/README.md) | Spaced Repetition & Deep Review (Tree Construction (Pre + Inorder)) | [105. Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | ⬜ |
| [DAY 077](./roadmap/days/DAY%20077%20-%20Tree%20Serialization/README.md) | Tree Serialization | [297. Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | ⬜ |
| [DAY 078](./roadmap/days/DAY%20078%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Tree%20Serialization)/README.md) | Spaced Repetition & Deep Review (Tree Serialization) | [297. Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | ⬜ |
| [DAY 079](./roadmap/days/DAY%20079%20-%20Binary%20Tree%20Max%20Path%20Sum/README.md) | Binary Tree Max Path Sum | [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | ⬜ |
| [DAY 080](./roadmap/days/DAY%20080%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Binary%20Tree%20Max%20Path%20Sum)/README.md) | Spaced Repetition & Deep Review (Binary Tree Max Path Sum) | [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | ⬜ |
| [DAY 081](./roadmap/days/DAY%20081%20-%20Copy%20List%20with%20Random%20Pointer/README.md) | Copy List with Random Pointer | [138. Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | ⬜ |
| [DAY 082](./roadmap/days/DAY%20082%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Copy%20List%20with%20Random%20Pointer)/README.md) | Spaced Repetition & Deep Review (Copy List with Random Pointer) | [138. Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | ⬜ |
| [DAY 083](./roadmap/days/DAY%20083%20-%20Time-Based%20Key-Value%20Store/README.md) | Time-Based Key-Value Store | [981. Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | ⬜ |
| [DAY 084](./roadmap/days/DAY%20084%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Time-Based%20Key-Value%20Store)/README.md) | Spaced Repetition & Deep Review (Time-Based Key-Value Store) | [981. Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | ⬜ |
| [DAY 085](./roadmap/days/DAY%20085%20-%20Ship%20Packages%20(Binary%20Search)/README.md) | Ship Packages (Binary Search) | [1011. Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | ⬜ |
| [DAY 086](./roadmap/days/DAY%20086%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Ship%20Packages%20(Binary%20Search))/README.md) | Spaced Repetition & Deep Review (Ship Packages (Binary Search)) | [1011. Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | ⬜ |
| [DAY 087](./roadmap/days/DAY%20087%20-%20Task%20Scheduler%20(Heap%20+%20Greedy)/README.md) | Task Scheduler (Heap + Greedy) | [621. Task Scheduler](https://leetcode.com/problems/task-scheduler/) | ⬜ |
| [DAY 088](./roadmap/days/DAY%20088%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Task%20Scheduler%20(Heap%20+%20Greedy))/README.md) | Spaced Repetition & Deep Review (Task Scheduler (Heap + Greedy)) | [621. Task Scheduler](https://leetcode.com/problems/task-scheduler/) | ⬜ |
| [DAY 089](./roadmap/days/DAY%20089%20-%20Design%20Twitter%20(Design%20+%20Heap)/README.md) | Design Twitter (Design + Heap) | [355. Design Twitter](https://leetcode.com/problems/design-twitter/) | ⬜ |
| [DAY 090](./roadmap/days/DAY%20090%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Design%20Twitter%20(Design%20+%20Heap))/README.md) | Spaced Repetition & Deep Review (Design Twitter (Design + Heap)) | [355. Design Twitter](https://leetcode.com/problems/design-twitter/) | ⬜ |

### Phase 5: Extended Mastery II — 2D DP & Hard Backtracking · *Months 5–6*
| Day | Topic | Problems | Status |
|---|---|---|---|
| [DAY 091](./roadmap/days/DAY%20091%20-%2001%20Knapsack%20(Partition%20Equal%20Subset)/README.md) | 0/1 Knapsack (Partition Equal Subset) | [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | ⬜ |
| [DAY 092](./roadmap/days/DAY%20092%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(01%20Knapsack%20(Partition%20Equal%20Subset))/README.md) | Spaced Repetition & Deep Review (0/1 Knapsack (Partition Equal Subset)) | [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | ⬜ |
| [DAY 093](./roadmap/days/DAY%20093%20-%20Unbounded%20Knapsack%20(Coin%20Change%20II)/README.md) | Unbounded Knapsack (Coin Change II) | [518. Coin Change II](https://leetcode.com/problems/coin-change-ii/) | ⬜ |
| [DAY 094](./roadmap/days/DAY%20094%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Unbounded%20Knapsack%20(Coin%20Change%20II))/README.md) | Spaced Repetition & Deep Review (Unbounded Knapsack (Coin Change II)) | [518. Coin Change II](https://leetcode.com/problems/coin-change-ii/) | ⬜ |
| [DAY 095](./roadmap/days/DAY%20095%20-%20Target%20Sum%20(Memoization)/README.md) | Target Sum (Memoization) | [494. Target Sum](https://leetcode.com/problems/target-sum/) | ⬜ |
| [DAY 096](./roadmap/days/DAY%20096%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Target%20Sum%20(Memoization))/README.md) | Spaced Repetition & Deep Review (Target Sum (Memoization)) | [494. Target Sum](https://leetcode.com/problems/target-sum/) | ⬜ |
| [DAY 097](./roadmap/days/DAY%20097%20-%20Edit%20Distance/README.md) | Edit Distance | [72. Edit Distance](https://leetcode.com/problems/edit-distance/) | ⬜ |
| [DAY 098](./roadmap/days/DAY%20098%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Edit%20Distance)/README.md) | Spaced Repetition & Deep Review (Edit Distance) | [72. Edit Distance](https://leetcode.com/problems/edit-distance/) | ⬜ |
| [DAY 099](./roadmap/days/DAY%20099%20-%20Interleaving%20String/README.md) | Interleaving String | [97. Interleaving String](https://leetcode.com/problems/interleaving-string/) | ⬜ |
| [DAY 100](./roadmap/days/DAY%20100%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Interleaving%20String)/README.md) | Spaced Repetition & Deep Review (Interleaving String) | [97. Interleaving String](https://leetcode.com/problems/interleaving-string/) | ⬜ |
| [DAY 101](./roadmap/days/DAY%20101%20-%20Stock%20with%20Cooldown%20(State%20DP)/README.md) | Stock with Cooldown (State DP) | [309. Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | ⬜ |
| [DAY 102](./roadmap/days/DAY%20102%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Stock%20with%20Cooldown%20(State%20DP))/README.md) | Spaced Repetition & Deep Review (Stock with Cooldown (State DP)) | [309. Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | ⬜ |
| [DAY 103](./roadmap/days/DAY%20103%20-%20Decode%20Ways/README.md) | Decode Ways | [91. Decode Ways](https://leetcode.com/problems/decode-ways/) | ⬜ |
| [DAY 104](./roadmap/days/DAY%20104%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Decode%20Ways)/README.md) | Spaced Repetition & Deep Review (Decode Ways) | [91. Decode Ways](https://leetcode.com/problems/decode-ways/) | ⬜ |
| [DAY 105](./roadmap/days/DAY%20105%20-%20Palindromic%20Substrings/README.md) | Palindromic Substrings | [647. Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) | ⬜ |
| [DAY 106](./roadmap/days/DAY%20106%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Palindromic%20Substrings)/README.md) | Spaced Repetition & Deep Review (Palindromic Substrings) | [647. Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) | ⬜ |
| [DAY 107](./roadmap/days/DAY%20107%20-%20Combination%20Sum%20II%20(Dedup)/README.md) | Combination Sum II (Dedup) | [40. Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | ⬜ |
| [DAY 108](./roadmap/days/DAY%20108%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Combination%20Sum%20II%20(Dedup))/README.md) | Spaced Repetition & Deep Review (Combination Sum II (Dedup)) | [40. Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | ⬜ |
| [DAY 109](./roadmap/days/DAY%20109%20-%20Palindrome%20Partitioning/README.md) | Palindrome Partitioning | [131. Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | ⬜ |
| [DAY 110](./roadmap/days/DAY%20110%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Palindrome%20Partitioning)/README.md) | Spaced Repetition & Deep Review (Palindrome Partitioning) | [131. Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | ⬜ |
| [DAY 111](./roadmap/days/DAY%20111%20-%20N-Queens%20(Hard%20Backtracking)/README.md) | N-Queens (Hard Backtracking) | [51. N-Queens](https://leetcode.com/problems/n-queens/) | ⬜ |
| [DAY 112](./roadmap/days/DAY%20112%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(N-Queens%20(Hard%20Backtracking))/README.md) | Spaced Repetition & Deep Review (N-Queens (Hard Backtracking)) | [51. N-Queens](https://leetcode.com/problems/n-queens/) | ⬜ |
| [DAY 113](./roadmap/days/DAY%20113%20-%20Sliding%20Window%20Maximum%20(Deque)/README.md) | Sliding Window Maximum (Deque) | [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | ⬜ |
| [DAY 114](./roadmap/days/DAY%20114%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Sliding%20Window%20Maximum%20(Deque))/README.md) | Spaced Repetition & Deep Review (Sliding Window Maximum (Deque)) | [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | ⬜ |
| [DAY 115](./roadmap/days/DAY%20115%20-%20Minimum%20Window%20Substring/README.md) | Minimum Window Substring | [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | ⬜ |
| [DAY 116](./roadmap/days/DAY%20116%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Minimum%20Window%20Substring)/README.md) | Spaced Repetition & Deep Review (Minimum Window Substring) | [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | ⬜ |
| [DAY 117](./roadmap/days/DAY%20117%20-%20Largest%20Rectangle%20in%20Histogram/README.md) | Largest Rectangle in Histogram | [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | ⬜ |
| [DAY 118](./roadmap/days/DAY%20118%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Largest%20Rectangle%20in%20Histogram)/README.md) | Spaced Repetition & Deep Review (Largest Rectangle in Histogram) | [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | ⬜ |
| [DAY 119](./roadmap/days/DAY%20119%20-%20Trapping%20Rain%20Water/README.md) | Trapping Rain Water | [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | ⬜ |
| [DAY 120](./roadmap/days/DAY%20120%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Trapping%20Rain%20Water)/README.md) | Spaced Repetition & Deep Review (Trapping Rain Water) | [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | ⬜ |

### Phase 6: Extended Mastery III — Advanced Graphs, Strings & Sweep Line · *Months 7–9*
| Day | Topic | Problems | Status |
|---|---|---|---|
| [DAY 121](./roadmap/days/DAY%20121%20-%20Word%20Ladder%20(Bidirectional%20BFS)/README.md) | Word Ladder (Bidirectional BFS) | [127. Word Ladder](https://leetcode.com/problems/word-ladder/) | ⬜ |
| [DAY 122](./roadmap/days/DAY%20122%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Word%20Ladder%20(Bidirectional%20BFS))/README.md) | Spaced Repetition & Deep Review (Word Ladder (Bidirectional BFS)) | [127. Word Ladder](https://leetcode.com/problems/word-ladder/) | ⬜ |
| [DAY 123](./roadmap/days/DAY%20123%20-%20Swim%20in%20Rising%20Water%20(Grid%20Dijkstra)/README.md) | Swim in Rising Water (Grid Dijkstra) | [778. Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | ⬜ |
| [DAY 124](./roadmap/days/DAY%20124%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Swim%20in%20Rising%20Water%20(Grid%20Dijkstra))/README.md) | Spaced Repetition & Deep Review (Swim in Rising Water (Grid Dijkstra)) | [778. Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | ⬜ |
| [DAY 125](./roadmap/days/DAY%20125%20-%20Reconstruct%20Itinerary%20(Eulerian%20Path)/README.md) | Reconstruct Itinerary (Eulerian Path) | [332. Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/) | ⬜ |
| [DAY 126](./roadmap/days/DAY%20126%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Reconstruct%20Itinerary%20(Eulerian%20Path))/README.md) | Spaced Repetition & Deep Review (Reconstruct Itinerary (Eulerian Path)) | [332. Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/) | ⬜ |
| [DAY 127](./roadmap/days/DAY%20127%20-%20Word%20Search%20II%20(Trie%20+%20Backtracking)/README.md) | Word Search II (Trie + Backtracking) | [212. Word Search II](https://leetcode.com/problems/word-search-ii/) | ⬜ |
| [DAY 128](./roadmap/days/DAY%20128%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Word%20Search%20II%20(Trie%20+%20Backtracking))/README.md) | Spaced Repetition & Deep Review (Word Search II (Trie + Backtracking)) | [212. Word Search II](https://leetcode.com/problems/word-search-ii/) | ⬜ |
| [DAY 129](./roadmap/days/DAY%20129%20-%20Longest%20Increasing%20Path%20in%20Matrix/README.md) | Longest Increasing Path in Matrix | [329. Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | ⬜ |
| [DAY 130](./roadmap/days/DAY%20130%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Longest%20Increasing%20Path%20in%20Matrix)/README.md) | Spaced Repetition & Deep Review (Longest Increasing Path in Matrix) | [329. Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | ⬜ |
| [DAY 131](./roadmap/days/DAY%20131%20-%20Distinct%20Subsequences/README.md) | Distinct Subsequences | [115. Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) | ⬜ |
| [DAY 132](./roadmap/days/DAY%20132%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Distinct%20Subsequences)/README.md) | Spaced Repetition & Deep Review (Distinct Subsequences) | [115. Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) | ⬜ |
| [DAY 133](./roadmap/days/DAY%20133%20-%20Burst%20Balloons%20(Interval%20DP)/README.md) | Burst Balloons (Interval DP) | [312. Burst Balloons](https://leetcode.com/problems/burst-balloons/) | ⬜ |
| [DAY 134](./roadmap/days/DAY%20134%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Burst%20Balloons%20(Interval%20DP))/README.md) | Spaced Repetition & Deep Review (Burst Balloons (Interval DP)) | [312. Burst Balloons](https://leetcode.com/problems/burst-balloons/) | ⬜ |
| [DAY 135](./roadmap/days/DAY%20135%20-%20Regular%20Expression%20Matching/README.md) | Regular Expression Matching | [10. Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | ⬜ |
| [DAY 136](./roadmap/days/DAY%20136%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Regular%20Expression%20Matching)/README.md) | Spaced Repetition & Deep Review (Regular Expression Matching) | [10. Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | ⬜ |
| [DAY 137](./roadmap/days/DAY%20137%20-%20Median%20of%20Two%20Sorted%20Arrays/README.md) | Median of Two Sorted Arrays | [4. Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | ⬜ |
| [DAY 138](./roadmap/days/DAY%20138%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Median%20of%20Two%20Sorted%20Arrays)/README.md) | Spaced Repetition & Deep Review (Median of Two Sorted Arrays) | [4. Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | ⬜ |
| [DAY 139](./roadmap/days/DAY%20139%20-%20Find%20Median%20from%20Data%20Stream/README.md) | Find Median from Data Stream | [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | ⬜ |
| [DAY 140](./roadmap/days/DAY%20140%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Find%20Median%20from%20Data%20Stream)/README.md) | Spaced Repetition & Deep Review (Find Median from Data Stream) | [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | ⬜ |
| [DAY 141](./roadmap/days/DAY%20141%20-%20Merge%20k%20Sorted%20Lists/README.md) | Merge k Sorted Lists | [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | ⬜ |
| [DAY 142](./roadmap/days/DAY%20142%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Merge%20k%20Sorted%20Lists)/README.md) | Spaced Repetition & Deep Review (Merge k Sorted Lists) | [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | ⬜ |
| [DAY 143](./roadmap/days/DAY%20143%20-%20Reverse%20Nodes%20in%20k-Group/README.md) | Reverse Nodes in k-Group | [25. Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | ⬜ |
| [DAY 144](./roadmap/days/DAY%20144%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Reverse%20Nodes%20in%20k-Group)/README.md) | Spaced Repetition & Deep Review (Reverse Nodes in k-Group) | [25. Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | ⬜ |
| [DAY 145](./roadmap/days/DAY%20145%20-%20Accounts%20Merge%20(DSU%20+%20Hashing)/README.md) | Accounts Merge (DSU + Hashing) | [721. Accounts Merge](https://leetcode.com/problems/accounts-merge/) | ⬜ |
| [DAY 146](./roadmap/days/DAY%20146%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Accounts%20Merge%20(DSU%20+%20Hashing))/README.md) | Spaced Repetition & Deep Review (Accounts Merge (DSU + Hashing)) | [721. Accounts Merge](https://leetcode.com/problems/accounts-merge/) | ⬜ |
| [DAY 147](./roadmap/days/DAY%20147%20-%20Evaluate%20Division%20(Weighted%20Graph)/README.md) | Evaluate Division (Weighted Graph) | [399. Evaluate Division](https://leetcode.com/problems/evaluate-division/) | ⬜ |
| [DAY 148](./roadmap/days/DAY%20148%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Evaluate%20Division%20(Weighted%20Graph))/README.md) | Spaced Repetition & Deep Review (Evaluate Division (Weighted Graph)) | [399. Evaluate Division](https://leetcode.com/problems/evaluate-division/) | ⬜ |
| [DAY 149](./roadmap/days/DAY%20149%20-%20Course%20Schedule%20IV%20(Reachability)/README.md) | Course Schedule IV (Reachability) | [1462. Course Schedule IV](https://leetcode.com/problems/course-schedule-iv/) | ⬜ |
| [DAY 150](./roadmap/days/DAY%20150%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Course%20Schedule%20IV%20(Reachability))/README.md) | Spaced Repetition & Deep Review (Course Schedule IV (Reachability)) | [1462. Course Schedule IV](https://leetcode.com/problems/course-schedule-iv/) | ⬜ |

### Phase 7: Extended Mastery IV — Segment Trees, System Design & Hard Bosses · *Months 10–12*
| Day | Topic | Problems | Status |
|---|---|---|---|
| [DAY 151](./roadmap/days/DAY%20151%20-%20Range%20Sum%20Query%20-%20Mutable%20(BIT%20%20SegTree)/README.md) | Range Sum Query - Mutable (BIT / SegTree) | [307. Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable/) | ⬜ |
| [DAY 152](./roadmap/days/DAY%20152%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Range%20Sum%20Query%20-%20Mutable%20(BIT%20%20SegTree))/README.md) | Spaced Repetition & Deep Review (Range Sum Query - Mutable (BIT / SegTree)) | [307. Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable/) | ⬜ |
| [DAY 153](./roadmap/days/DAY%20153%20-%20Count%20of%20Smaller%20Numbers%20After%20Self/README.md) | Count of Smaller Numbers After Self | [315. Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) | ⬜ |
| [DAY 154](./roadmap/days/DAY%20154%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Count%20of%20Smaller%20Numbers%20After%20Self)/README.md) | Spaced Repetition & Deep Review (Count of Smaller Numbers After Self) | [315. Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) | ⬜ |
| [DAY 155](./roadmap/days/DAY%20155%20-%20LFU%20Cache%20(O(1)%20Design)/README.md) | LFU Cache (O(1) Design) | [460. LFU Cache](https://leetcode.com/problems/lfu-cache/) | ⬜ |
| [DAY 156](./roadmap/days/DAY%20156%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(LFU%20Cache%20(O(1)%20Design))/README.md) | Spaced Repetition & Deep Review (LFU Cache (O(1) Design)) | [460. LFU Cache](https://leetcode.com/problems/lfu-cache/) | ⬜ |
| [DAY 157](./roadmap/days/DAY%20157%20-%20Insert%20Delete%20GetRandom%20O(1)/README.md) | Insert Delete GetRandom O(1) | [380. Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) | ⬜ |
| [DAY 158](./roadmap/days/DAY%20158%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Insert%20Delete%20GetRandom%20O(1))/README.md) | Spaced Repetition & Deep Review (Insert Delete GetRandom O(1)) | [380. Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) | ⬜ |
| [DAY 159](./roadmap/days/DAY%20159%20-%20All%20O`one%20Data%20Structure/README.md) | All O`one Data Structure | [432. All O`one Data Structure](https://leetcode.com/problems/all-oone-data-structure/) | ⬜ |
| [DAY 160](./roadmap/days/DAY%20160%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(All%20O`one%20Data%20Structure)/README.md) | Spaced Repetition & Deep Review (All O`one Data Structure) | [432. All O`one Data Structure](https://leetcode.com/problems/all-oone-data-structure/) | ⬜ |
| [DAY 161](./roadmap/days/DAY%20161%20-%20Basic%20Calculator/README.md) | Basic Calculator | [224. Basic Calculator](https://leetcode.com/problems/basic-calculator/) | ⬜ |
| [DAY 162](./roadmap/days/DAY%20162%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Basic%20Calculator)/README.md) | Spaced Repetition & Deep Review (Basic Calculator) | [224. Basic Calculator](https://leetcode.com/problems/basic-calculator/) | ⬜ |
| [DAY 163](./roadmap/days/DAY%20163%20-%20Alien%20Dictionary%20%20Topo%20Order/README.md) | Alien Dictionary / Topo Order | [269. Course Schedule II (Review)](https://leetcode.com/problems/course-schedule-ii/) | ⬜ |
| [DAY 164](./roadmap/days/DAY%20164%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Alien%20Dictionary%20%20Topo%20Order)/README.md) | Spaced Repetition & Deep Review (Alien Dictionary / Topo Order) | [269. Course Schedule II (Review)](https://leetcode.com/problems/course-schedule-ii/) | ⬜ |
| [DAY 165](./roadmap/days/DAY%20165%20-%20Critical%20Connections%20(Tarjan%20Bridges)/README.md) | Critical Connections (Tarjan Bridges) | [1192. Critical Connections in a Network](https://leetcode.com/problems/critical-connections-in-a-network/) | ⬜ |
| [DAY 166](./roadmap/days/DAY%20166%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Critical%20Connections%20(Tarjan%20Bridges))/README.md) | Spaced Repetition & Deep Review (Critical Connections (Tarjan Bridges)) | [1192. Critical Connections in a Network](https://leetcode.com/problems/critical-connections-in-a-network/) | ⬜ |
| [DAY 167](./roadmap/days/DAY%20167%20-%20Wildcard%20Matching/README.md) | Wildcard Matching | [44. Wildcard Matching](https://leetcode.com/problems/wildcard-matching/) | ⬜ |
| [DAY 168](./roadmap/days/DAY%20168%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Wildcard%20Matching)/README.md) | Spaced Repetition & Deep Review (Wildcard Matching) | [44. Wildcard Matching](https://leetcode.com/problems/wildcard-matching/) | ⬜ |
| [DAY 169](./roadmap/days/DAY%20169%20-%20Shortest%20Path%20Visiting%20All%20Nodes%20(Bitmask%20BFS)/README.md) | Shortest Path Visiting All Nodes (Bitmask BFS) | [847. Shortest Path Visiting All Nodes](https://leetcode.com/problems/shortest-path-visiting-all-nodes/) | ⬜ |
| [DAY 170](./roadmap/days/DAY%20170%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Shortest%20Path%20Visiting%20All%20Nodes%20(Bitmask%20BFS))/README.md) | Spaced Repetition & Deep Review (Shortest Path Visiting All Nodes (Bitmask BFS)) | [847. Shortest Path Visiting All Nodes](https://leetcode.com/problems/shortest-path-visiting-all-nodes/) | ⬜ |
| [DAY 171](./roadmap/days/DAY%20171%20-%20Number%20of%20Digit%20One%20(Digit%20DP)/README.md) | Number of Digit One (Digit DP) | [233. Number of Digit One](https://leetcode.com/problems/number-of-digit-one/) | ⬜ |
| [DAY 172](./roadmap/days/DAY%20172%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Number%20of%20Digit%20One%20(Digit%20DP))/README.md) | Spaced Repetition & Deep Review (Number of Digit One (Digit DP)) | [233. Number of Digit One](https://leetcode.com/problems/number-of-digit-one/) | ⬜ |
| [DAY 173](./roadmap/days/DAY%20173%20-%20The%20Skyline%20Problem%20(Sweep%20Line)/README.md) | The Skyline Problem (Sweep Line) | [218. The Skyline Problem](https://leetcode.com/problems/the-skyline-problem/) | ⬜ |
| [DAY 174](./roadmap/days/DAY%20174%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(The%20Skyline%20Problem%20(Sweep%20Line))/README.md) | Spaced Repetition & Deep Review (The Skyline Problem (Sweep Line)) | [218. The Skyline Problem](https://leetcode.com/problems/the-skyline-problem/) | ⬜ |
| [DAY 175](./roadmap/days/DAY%20175%20-%20First%20Missing%20Positive/README.md) | First Missing Positive | [41. First Missing Positive](https://leetcode.com/problems/first-missing-positive/) | ⬜ |
| [DAY 176](./roadmap/days/DAY%20176%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(First%20Missing%20Positive)/README.md) | Spaced Repetition & Deep Review (First Missing Positive) | [41. First Missing Positive](https://leetcode.com/problems/first-missing-positive/) | ⬜ |
| [DAY 177](./roadmap/days/DAY%20177%20-%20Split%20Array%20Largest%20Sum/README.md) | Split Array Largest Sum | [410. Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | ⬜ |
| [DAY 178](./roadmap/days/DAY%20178%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(Split%20Array%20Largest%20Sum)/README.md) | Spaced Repetition & Deep Review (Split Array Largest Sum) | [410. Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | ⬜ |
| [DAY 179](./roadmap/days/DAY%20179%20-%201-Year%20Mastery%20Capstone%20Review/README.md) | 1-Year Mastery Capstone Review | [146. LRU Cache (Final Timed Drill)](https://leetcode.com/problems/lru-cache/) | ⬜ |
| [DAY 180](./roadmap/days/DAY%20180%20-%20Spaced%20Repetition%20&%20Deep%20Review%20(1-Year%20Mastery%20Capstone%20Review)/README.md) | Spaced Repetition & Deep Review (1-Year Mastery Capstone Review) | [146. LRU Cache (Final Timed Drill)](https://leetcode.com/problems/lru-cache/) | ⬜ |
