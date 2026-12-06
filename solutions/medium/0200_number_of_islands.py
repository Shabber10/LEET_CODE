"""200. Number of Islands (Medium)"""


def num_islands(grid: list[list[str]]) -> int:
    """
    Count connected '1' islands using grid DFS.
    Time Complexity: O(rows * cols)
    Space Complexity: O(rows * cols) worst-case recursion
    """
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited: set[tuple[int, int]] = set()

    def dfs(r: int, c: int) -> None:
        if r < 0 or r >= rows or c < 0 or c >= cols or (r, c) in visited or grid[r][c] != "1":
            return
        visited.add((r, c))
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                islands += 1
                dfs(r, c)
    return islands
