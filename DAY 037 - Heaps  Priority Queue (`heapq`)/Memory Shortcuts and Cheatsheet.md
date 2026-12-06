# ⚡ Day 037 - Memory Shortcuts & Interview Q&A

## 1. One-Line Memory Hook
> Python `heapq` is a min-heap; push `-x` to simulate a max-heap.

## 2. Complexity Snapshot
- **Optimal Time:** `O(n log k)`
- **Optimal Space:** `O(k)`

## 3. Interview Q&A (Self-Check)
**Q1. How do you make a Max-Heap in Python?**
- *Answer:* Python's `heapq` only has a min-heap, so push `-val` and negate again when popping (`-heapq.heappop(h)`).
