# Day 43: Multi-Source BFS & Border DFS

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
A **Graph** is a set of nodes (vertices) connected by edges—grids, networks, dependencies. Use **DFS/BFS** with a `visited` set to avoid infinite loops. **Topological Sort** orders dependencies (DAGs), **Union-Find** groups connected components, and **Dijkstra** finds shortest weighted paths.

**Today's Focus (Multi-Source BFS & Border DFS):**
> 💡 Push all starting sources into `deque` at time 0 for simultaneous multi-source BFS.

## 2. When to Use This Pattern
- Counting islands, flood fill, or shortest path in an unweighted grid → **Grid DFS / BFS**.
- Course prerequisites or build order → **Topological Sort (Kahn's BFS)**.
- Dynamic connectivity / cycle detection in undirected graphs → **Union-Find**.
- Minimum cost path with non-negative edge weights → **Dijkstra (`heapq`)**.

## 3. Reusable Python Template
```python
# Grid DFS / BFS Template
rows, cols = len(grid), len(grid[0])
visited = set()

def dfs(r, c):
    if r < 0 or r >= rows or c < 0 or c >= cols or (r, c) in visited or grid[r][c] == "0":
        return
    visited.add((r, c))
    for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
        dfs(r + dr, c + dc)
```

## 4. Common Beginner Mistakes to Avoid
- ⚠️ Forgetting to mark a node `visited` **when pushing it to the BFS queue** (marking on pop causes duplicate work/TLE!).
- ⚠️ Not checking grid bounds `0 <= r < rows and 0 <= c < cols` before accessing `grid[r][c]`.
- ⚠️ Running Dijkstra on graphs with negative edge weights (use Bellman-Ford instead).

## 5. Today's LeetCode Problems
| # | Problem | Difficulty | File | Status |
|---|---|---|---|---|
| 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | [`01_994_rotting_oranges.py`](./01_994_rotting_oranges.py) | ⬜ |
| 417 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium | [`02_417_pacific_atlantic_water_flow.py`](./02_417_pacific_atlantic_water_flow.py) | ⬜ |
| 130 | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | Medium | [`03_130_surrounded_regions.py`](./03_130_surrounded_regions.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
