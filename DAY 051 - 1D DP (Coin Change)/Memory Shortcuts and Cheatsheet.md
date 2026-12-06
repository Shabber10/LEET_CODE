# ⚡ Day 051 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Initialize `dp = [float('inf')] * (amount + 1)` with `dp[0] = 0`.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n)`
- **Optimal Space:** `O(n) (or `O(1)` with 2 rolling vars)`

## 3. Interview Q&A (Self-Check)
**Q1. What is the easiest way for a beginner to write DP?**
- *Answer:* Always write **Top-Down Recursion + `@cache`** first; only convert to a `dp[]` loop if needed.
