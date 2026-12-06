# ⚡ Day 017 Memory Shortcuts: Sliding Window with Frequency Cap

- **One-Line Rule:** Window is valid when `(window_len - max_freq) <= k`.
- **Target Complexity:** Time `O(n)`, Space `O(k) or O(n)`
- **Pre-Submit Checklist:**
  - Did I handle empty / single-element inputs?
  - Are my loop bounds off-by-one safe?
  - Did I avoid `O(n²)` operations like `x in list` or `list.pop(0)` inside loops?
