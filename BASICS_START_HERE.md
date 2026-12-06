# 🧠 DSA From Scratch: Complete Beginner's Guide (For Python Developers)

Welcome! You already know **intermediate Python** (`lists`, `dicts`, `loops`, `functions`, `classes`). That means you already know **how to code**—now you are learning **how to think about data and speed** (Data Structures & Algorithms).

Read this page **before starting Day 01**. Everything in the next 60 days builds on these fundamentals.

---

## 1. What is DSA? (In Plain English)
- **Data Structure:** A way to organize and store data in memory so you can use it efficiently.
  - *Example:* Looking up a word in a **dictionary** (`dict`) takes 1 step, whereas scanning a **list** (`list`) from start to end takes `N` steps.
- **Algorithm:** A step-by-step recipe to solve a problem using a data structure.
  - *Example:* Searching a sorted phonebook by opening it in the middle (**Binary Search**) instead of reading page 1, page 2, page 3...

---

## 2. What is Big-O Notation? (Time & Space Complexity)
Big-O measures **how fast your code grows slower** as the input size `n` gets huge (e.g., `n = 100,000` items). We don't measure exact seconds—we count **operations**.

### The 6 Big-O Speeds You Must Know (Fastest → Slowest)

| Big-O | Name | Real-Life Analogy | Python Example | Max `n` that passes on LeetCode (~1 sec) |
|---|---|---|---|---|
| **O(1)** | Constant | Checking the 1st item in a box | `arr[0]`, `d[key]`, `x in my_set` | Any `n` |
| **O(log n)** | Logarithmic | Splitting a dictionary in half repeatedly | Binary Search (`bisect`) | `n = 10^18` |
| **O(n)** | Linear | Reading every page of a book once | `for x in arr:` | `n = 10^7` |
| **O(n log n)** | Linearithmic | Sorting a deck of cards efficiently | `arr.sort()`, `sorted(arr)` | `n = 10^5` |
| **O(n²)** | Quadratic | Comparing every person in a room with every other person | Nested loop `for i: for j:` | `n = 2,000` |
| **O(2ⁿ)** | Exponential | Trying every possible subset | Naive recursion without caching | `n = 20` |

### What is Space Complexity?
Space complexity measures **extra memory** your code creates:
- Creating a few variables (`total = 0`, `left = 0`, `right = len(nums) - 1`) → **O(1) space**
- Creating a `set`, `dict`, or new `list` of size `n` → **O(n) space**
- Recursion call stack of depth `h` → **O(h) space**

---

## 3. How Python's Built-in Data Structures Actually Work
Since you know Python, here is what happens *under the hood* when you use Python's built-ins:

### 1. `list` (Dynamic Array)
- `arr[i]` (index access): **O(1)**
- `arr.append(x)` (add to end): **O(1)**
- `arr.pop()` (remove from end): **O(1)**
- `arr.insert(0, x)` or `arr.pop(0)` (front): **O(n)** ⚠️ *Slow! Everything shifts!*
- `x in arr` (search): **O(n)** ⚠️ *Scans the whole list!*

### 2. `dict` and `set` (Hash Tables)
- `d[key]`, `d[key] = val`, `key in d`: **O(1) average** ⚡
- `s.add(x)`, `s.remove(x)`, `x in s`: **O(1) average** ⚡
- **Golden Rule:** Whenever your brute-force solution has `if x in my_list:` inside a loop, convert `my_list` to a `set` or `dict` to drop from **O(n²)** to **O(n)**!

### 3. `str` (Immutable Strings)
- Strings in Python **cannot be changed in-place**.
- Doing `res += char` inside a loop creates a brand new string every time → **O(n²)**!
- **Fix:** Append to a list `parts.append(char)` and finish with `"".join(parts)` → **O(n)**.

### 4. `collections.deque` (Double-Ended Queue)
- Unlike `list`, `deque.popleft()` and `deque.appendleft()` are **O(1)**!
- Always use `deque` for **Queues** and **BFS** (Breadth-First Search).

### 5. `heapq` (Priority Queue / Min-Heap)
- Keeps the smallest element at `heap[0]` in **O(1)**, and `heappush` / `heappop` in **O(log n)**.
- Python only has a **min-heap**. To make a **max-heap**, push negative numbers (`-x`).

---

## 4. The 4-Step Framework for Every LeetCode Problem
Never jump straight into coding. Follow these 4 steps on every single problem:

1. **Understand & Trace:** Read the problem, check the constraints (e.g., if `n <= 10^5`, `O(n²)` will get Time Limit Exceeded!), and trace 1 example by hand.
2. **Brute Force First:** Ask: *"What is the simplest, most obvious way to solve this, even if it's slow?"* (Usually nested loops).
3. **Find the Bottleneck:** Look at what your brute force is repeating.
   - Repeatedly searching? → Use a **`set` or `dict`**.
   - Repeatedly checking pairs in a sorted array? → Use **Two Pointers**.
   - Repeatedly recalculating subarray sums? → Use **Sliding Window** or **Prefix Sum**.
   - Repeatedly solving the same subproblem? → Use **Dynamic Programming (memoization)**.
4. **Code, Test, & Explain:** Write clean Python, test edge cases (`[]`, `[1]`, negative numbers, duplicates), and write your explanation in your own words.

---

## 5. Ready? Start Here!
Open **[DAY 001 - Big-O & What Is a Data Structure](./roadmap/days/DAY%20001%20-%20Big-O%20%26%20What%20Is%20a%20Data%20Structure/README.md)** and solve your first 3 problems!
