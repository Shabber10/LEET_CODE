# ⚡ Day 038 Memory Shortcuts: Top-K with Heaps

- **One-Line Rule:** Maintain a min-heap of size `k` so `heap[0]` is always the Kth largest.
- **Target Complexity:** Time `O(n log k)`, Space `O(k)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
