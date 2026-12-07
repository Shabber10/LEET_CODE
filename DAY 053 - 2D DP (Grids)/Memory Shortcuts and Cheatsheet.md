# ⚡ Day 053 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> `dp[r][c] = dp[r-1][c] + dp[r][c-1]` for grid path counting.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(n) (or `O(1)` with 2 rolling vars)`

## 3. Interview Q&A (Self-Check)
**Q1. What is the easiest way for a beginner to write DP?**
- *Answer:* Always write **Top-Down Recursion + `@cache`** first; only convert to a `dp[]` loop if needed.
