# 🚀 60-Day Python DSA & LeetCode Roadmap

Welcome to your complete **Zero-to-Advanced Data Structures & Algorithms (DSA)** roadmap in **Python**.

- **LeetCode Profile:** [shabber_hussain](https://leetcode.com/u/shabber_hussain/)
- **GitHub Repository:** [Shabber10/LEET_CODE](https://github.com/Shabber10/LEET_CODE)

---

## 🌱 New to DSA? Start Here First!
👉 Read **[BASICS_START_HERE.md](./BASICS_START_HERE.md)** before Day 01! It explains Big-O, Python `list`/`dict`/`set` speeds, and the 4-step problem-solving method.

---

## How to Use This Repository
1. Open one `Day-XX` folder per day (or at your own pace).
2. Read the **Day's README.md** to learn the topic and Python tip first.
3. Open each `.py` file, read the problem on LeetCode using the link, and try solving it for **25–30 minutes** before looking at hints.
4. Write your **Intuition / Explanation**, **Time & Space Complexity**, and **Python Solution** inside the `.py` file.
5. Commit & push your daily progress to GitHub!

```bash
git add .
git commit -m "Day 01: Arrays & Hashing"
git push origin main
```

---

## Python DSA Quick Cheat Sheet
| Data Structure | Python Tool | Common Operations | Time Complexity |
|---|---|---|---|
| Dynamic Array | `list` | `append`, `pop()`, `arr[i]` | O(1) |
| Hash Map | `dict`, `defaultdict`, `Counter` | `d[k]`, `k in d` | O(1) avg |
| Hash Set | `set` | `s.add(x)`, `x in s` | O(1) avg |
| Stack | `list` | `append()`, `pop()`, `[-1]` | O(1) |
| Queue / Deque | `collections.deque` | `append()`, `popleft()` | O(1) |
| Min-Heap | `heapq` | `heappush`, `heappop`, `heapify` | O(log n) / O(n) |
| Binary Search | `bisect` | `bisect_left`, `bisect_right` | O(log n) |
| Memoization | `functools.cache` | `@cache` | O(1) lookup |

---

## 60-Day Progress Tracker

### Phase 1: Python Foundations, Arrays & Hashing (Days 1–7)
| Day | Topic | Problems | Status |
|---|---|---|---|
| [Day-01](./Day-01/README.md) | Big-O & Python Built-ins (List, Set, Dict) | [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/), [242. Valid Anagram](https://leetcode.com/problems/valid-anagram/), [1. Two Sum](https://leetcode.com/problems/two-sum/) | ⬜ |
| [Day-02](./Day-02/README.md) | Hashing & Frequency Maps | [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/), [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | ⬜ |
| [Day-03](./Day-03/README.md) | Prefix Sums & Running State | [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/), [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/), [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | ⬜ |
| [Day-04](./Day-04/README.md) | 2D Arrays & Matrix Traversal | [36. Valid Sudoku](https://leetcode.com/problems/valid-sudoku/), [54. Spiral Matrix](https://leetcode.com/problems/spiral-matrix/), [48. Rotate Image](https://leetcode.com/problems/rotate-image/) | ⬜ |
| [Day-05](./Day-05/README.md) | Sorting & Intervals | [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/), [57. Insert Interval](https://leetcode.com/problems/insert-interval/), [435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | ⬜ |
| [Day-06](./Day-06/README.md) | Strings & Sequence Hashing | [14. Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/), [151. Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string/), [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | ⬜ |
| [Day-07](./Day-07/README.md) | Phase 1 Review & In-Place Array Ops | [75. Sort Colors](https://leetcode.com/problems/sort-colors/), [169. Majority Element](https://leetcode.com/problems/majority-element/), [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/) | ⬜ |

### Phase 2: Two Pointers & Sliding Window (Days 8–13)
| Day | Topic | Problems | Status |
|---|---|---|---|
| [Day-08](./Day-08/README.md) | Two Pointers (Opposite Ends) | [125. Valid Palindrome](https://leetcode.com/problems/valid-palindrome/), [167. Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/), [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | ⬜ |
| [Day-09](./Day-09/README.md) | Two Pointers (3Sum & Trapping Rain Water) | [15. 3Sum](https://leetcode.com/problems/3sum/), [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | ⬜ |
| [Day-10](./Day-10/README.md) | Fixed-Size Sliding Window | [643. Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/), [1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold](https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/), [567. Permutation in String](https://leetcode.com/problems/permutation-in-string/) | ⬜ |
| [Day-11](./Day-11/README.md) | Variable-Size Sliding Window | [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/), [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | ⬜ |
| [Day-12](./Day-12/README.md) | Advanced Sliding Window | [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/), [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | ⬜ |
| [Day-13](./Day-13/README.md) | Phase 2 Review | [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/), [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | ⬜ |

### Phase 3: Stack, Queue & Binary Search (Days 14–20)
| Day | Topic | Problems | Status |
|---|---|---|---|
| [Day-14](./Day-14/README.md) | Stack Fundamentals | [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/), [155. Min Stack](https://leetcode.com/problems/min-stack/), [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | ⬜ |
| [Day-15](./Day-15/README.md) | Monotonic Stack | [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/), [496. Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/), [853. Car Fleet](https://leetcode.com/problems/car-fleet/) | ⬜ |
| [Day-16](./Day-16/README.md) | Hard Stack & Recursion-to-Stack | [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/), [22. Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | ⬜ |
| [Day-17](./Day-17/README.md) | Binary Search Basics | [704. Binary Search](https://leetcode.com/problems/binary-search/), [35. Search Insert Position](https://leetcode.com/problems/search-insert-position/), [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | ⬜ |
| [Day-18](./Day-18/README.md) | Binary Search on Rotated Arrays | [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/), [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | ⬜ |
| [Day-19](./Day-19/README.md) | Binary Search on Answer Space | [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/), [1011. Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | ⬜ |
| [Day-20](./Day-20/README.md) | Advanced Binary Search | [4. Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/), [981. Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | ⬜ |

### Phase 4: Linked Lists & Recursion (Days 21–26)
| Day | Topic | Problems | Status |
|---|---|---|---|
| [Day-21](./Day-21/README.md) | Linked List Basics | [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/), [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/), [141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | ⬜ |
| [Day-22](./Day-22/README.md) | Fast & Slow Pointers | [143. Reorder List](https://leetcode.com/problems/reorder-list/), [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/), [287. Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | ⬜ |
| [Day-23](./Day-23/README.md) | Linked List Pointer Manipulation | [138. Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/), [2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | ⬜ |
| [Day-24](./Day-24/README.md) | LRU Cache & Hard Linked Lists | [146. LRU Cache](https://leetcode.com/problems/lru-cache/), [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/), [25. Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | ⬜ |
| [Day-25](./Day-25/README.md) | Recursion Fundamentals | [509. Fibonacci Number](https://leetcode.com/problems/fibonacci-number/), [50. Pow(x, n)](https://leetcode.com/problems/powx-n/), [70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | ⬜ |
| [Day-26](./Day-26/README.md) | Phase 4 Review | [234. Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/), [160. Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/) | ⬜ |

### Phase 5: Trees, BST & Tries (Days 27–34)
| Day | Topic | Problems | Status |
|---|---|---|---|
| [Day-27](./Day-27/README.md) | Binary Tree DFS Basics | [226. Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/), [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/), [543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | ⬜ |
| [Day-28](./Day-28/README.md) | Tree Properties & Comparisons | [110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/), [100. Same Tree](https://leetcode.com/problems/same-tree/), [572. Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) | ⬜ |
| [Day-29](./Day-29/README.md) | Binary Tree BFS (Level Order) | [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/), [199. Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/), [1448. Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | ⬜ |
| [Day-30](./Day-30/README.md) | Binary Search Trees (BST) | [235. Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/), [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/), [230. Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | ⬜ |
| [Day-31](./Day-31/README.md) | Tree Construction & Max Path Sum | [105. Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/), [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | ⬜ |
| [Day-32](./Day-32/README.md) | Tree Serialization & LCA | [297. Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/), [236. Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | ⬜ |
| [Day-33](./Day-33/README.md) | Tries (Prefix Trees) | [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/), [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | ⬜ |
| [Day-34](./Day-34/README.md) | Hard Trie + Grid Backtracking | [212. Word Search II](https://leetcode.com/problems/word-search-ii/) | ⬜ |

### Phase 6: Heaps & Backtracking (Days 35–41)
| Day | Topic | Problems | Status |
|---|---|---|---|
| [Day-35](./Day-35/README.md) | Heaps / Priority Queue Basics (`heapq`) | [703. Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/), [1046. Last Stone Weight](https://leetcode.com/problems/last-stone-weight/), [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | ⬜ |
| [Day-36](./Day-36/README.md) | Heap Scheduling & K-Closest | [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/), [621. Task Scheduler](https://leetcode.com/problems/task-scheduler/) | ⬜ |
| [Day-37](./Day-37/README.md) | Design & Two-Heap Median | [355. Design Twitter](https://leetcode.com/problems/design-twitter/), [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | ⬜ |
| [Day-38](./Day-38/README.md) | Backtracking (Subsets & Combinations) | [78. Subsets](https://leetcode.com/problems/subsets/), [90. Subsets II](https://leetcode.com/problems/subsets-ii/), [77. Combinations](https://leetcode.com/problems/combinations/) | ⬜ |
| [Day-39](./Day-39/README.md) | Backtracking (Combination Sum & Permutations) | [39. Combination Sum](https://leetcode.com/problems/combination-sum/), [40. Combination Sum II](https://leetcode.com/problems/combination-sum-ii/), [46. Permutations](https://leetcode.com/problems/permutations/) | ⬜ |
| [Day-40](./Day-40/README.md) | Backtracking (Grid & String Partitioning) | [79. Word Search](https://leetcode.com/problems/word-search/), [131. Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/), [17. Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | ⬜ |
| [Day-41](./Day-41/README.md) | Hard Backtracking (N-Queens) | [51. N-Queens](https://leetcode.com/problems/n-queens/) | ⬜ |

### Phase 7: Graphs & Greedy Algorithms (Days 42–50)
| Day | Topic | Problems | Status |
|---|---|---|---|
| [Day-42](./Day-42/README.md) | Graph DFS & BFS on Grids | [200. Number of Islands](https://leetcode.com/problems/number-of-islands/), [695. Max Area of Island](https://leetcode.com/problems/max-area-of-island/), [133. Clone Graph](https://leetcode.com/problems/clone-graph/) | ⬜ |
| [Day-43](./Day-43/README.md) | Multi-Source BFS & Border DFS | [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/), [417. Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/), [130. Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | ⬜ |
| [Day-44](./Day-44/README.md) | Topological Sort (Kahn's BFS & Cycle Detection) | [207. Course Schedule](https://leetcode.com/problems/course-schedule/), [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | ⬜ |
| [Day-45](./Day-45/README.md) | Union-Find (Disjoint Set Union) | [684. Redundant Connection](https://leetcode.com/problems/redundant-connection/), [547. Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | ⬜ |
| [Day-46](./Day-46/README.md) | Shortest Path (Dijkstra & Bellman-Ford) | [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/), [787. Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | ⬜ |
| [Day-47](./Day-47/README.md) | Minimum Spanning Tree & Grid Dijkstra | [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/), [778. Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | ⬜ |
| [Day-48](./Day-48/README.md) | Hard Graph Traversal | [127. Word Ladder](https://leetcode.com/problems/word-ladder/), [332. Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/) | ⬜ |
| [Day-49](./Day-49/README.md) | Greedy Algorithms I | [55. Jump Game](https://leetcode.com/problems/jump-game/), [45. Jump Game II](https://leetcode.com/problems/jump-game-ii/), [134. Gas Station](https://leetcode.com/problems/gas-station/) | ⬜ |
| [Day-50](./Day-50/README.md) | Greedy Algorithms II | [846. Hand of Straights](https://leetcode.com/problems/hand-of-straights/), [763. Partition Labels](https://leetcode.com/problems/partition-labels/), [678. Valid Parenthesis String](https://leetcode.com/problems/valid-parenthesis-string/) | ⬜ |

### Phase 8: Dynamic Programming & Bit Manipulation (Days 51–60)
| Day | Topic | Problems | Status |
|---|---|---|---|
| [Day-51](./Day-51/README.md) | 1D Dynamic Programming Basics | [746. Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/), [198. House Robber](https://leetcode.com/problems/house-robber/), [213. House Robber II](https://leetcode.com/problems/house-robber-ii/) | ⬜ |
| [Day-52](./Day-52/README.md) | 1D DP (Palindromes & String Decoding) | [5. Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/), [647. Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/), [91. Decode Ways](https://leetcode.com/problems/decode-ways/) | ⬜ |
| [Day-53](./Day-53/README.md) | 1D DP (Coin Change & Word Break) | [322. Coin Change](https://leetcode.com/problems/coin-change/), [152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/), [139. Word Break](https://leetcode.com/problems/word-break/) | ⬜ |
| [Day-54](./Day-54/README.md) | 1D DP (Subsequences & Subset Sum) | [300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/), [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | ⬜ |
| [Day-55](./Day-55/README.md) | 2D Dynamic Programming (Grids & States) | [62. Unique Paths](https://leetcode.com/problems/unique-paths/), [64. Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/), [309. Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | ⬜ |
| [Day-56](./Day-56/README.md) | 2D DP on Two Strings | [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/), [72. Edit Distance](https://leetcode.com/problems/edit-distance/), [518. Coin Change II](https://leetcode.com/problems/coin-change-ii/) | ⬜ |
| [Day-57](./Day-57/README.md) | Hard 2D DP | [329. Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/), [115. Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/), [312. Burst Balloons](https://leetcode.com/problems/burst-balloons/) | ⬜ |
| [Day-58](./Day-58/README.md) | Hard String DP | [10. Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/), [97. Interleaving String](https://leetcode.com/problems/interleaving-string/) | ⬜ |
| [Day-59](./Day-59/README.md) | Bit Manipulation | [136. Single Number](https://leetcode.com/problems/single-number/), [191. Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/), [338. Counting Bits](https://leetcode.com/problems/counting-bits/), [268. Missing Number](https://leetcode.com/problems/missing-number/) | ⬜ |
| [Day-60](./Day-60/README.md) | Math, Matrix & Final Review | [202. Happy Number](https://leetcode.com/problems/happy-number/), [66. Plus One](https://leetcode.com/problems/plus-one/), [73. Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/), [43. Multiply Strings](https://leetcode.com/problems/multiply-strings/) | ⬜ |
