# ⚡ Day 015 Memory Shortcuts: Fixed-Size Sliding Window

- **One-Line Rule:** Add `nums[r]` and subtract `nums[r - k]` once window reaches size `k`.
- **Target Complexity:** Time `O(n)`, Space `O(k) or O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
