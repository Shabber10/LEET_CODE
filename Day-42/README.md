# Day 42: Graph DFS & BFS on Grids

> 🌱 *New to DSA? Make sure you've read [BASICS_START_HERE.md](../BASICS_START_HERE.md) first!*

---

## 1. Concept Explained Simply
A **Graph** is a set of nodes (vertices) connected by edges—grids, networks, dependencies. Use **DFS/BFS** with a `visited` set to avoid infinite loops. **Topological Sort** orders dependencies (DAGs), **Union-Find** groups connected components, and **Dijkstra** finds shortest weighted paths.

**Today's Focus (Graph DFS & BFS on Grids):**
> 💡 Use `directions = [(1,0), (-1,0), (0,1), (0,-1)]` and always check bounds + `visited`.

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
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | [`01_200_number_of_islands.py`](./01_200_number_of_islands.py) | ⬜ |
| 695 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium | [`02_695_max_area_of_island.py`](./02_695_max_area_of_island.py) | ⬜ |
| 133 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Medium | [`03_133_clone_graph.py`](./03_133_clone_graph.py) | ⬜ |

## 6. Daily Reflection (Fill After Solving)
- **What pattern clicked today?**
- **What mistake did I make and how did I fix it?**
