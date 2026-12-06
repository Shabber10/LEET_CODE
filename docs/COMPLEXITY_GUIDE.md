# ⏱️ Big-O Time & Space Complexity Guide

## 1. Python Built-In Operations Complexity
| Structure | Operation | Average | Worst Case | Notes |
|---|---|---|---|---|
| `list` | `arr[i]` | `O(1)` | `O(1)` | Direct pointer offset |
| `list` | `arr.append(x)` | `O(1)` amortized | `O(n)` | Occasional array resize |
| `list` | `arr.pop()` | `O(1)` | `O(1)` | From end |
| `list` | `arr.pop(0)` / `insert(0, x)` | `O(n)` | `O(n)` | Shifts all elements |
| `list` | `x in arr` | `O(n)` | `O(n)` | Linear scan |
| `list` | `arr.sort()` / `sorted(arr)` | `O(n log n)` | `O(n log n)` | Timsort (`O(n)` best on nearly sorted) |
| `dict` / `set` | `k in d`, `d[k]`, `s.add(x)` | `O(1)` average | `O(n)` | Worst case only on hash collisions |
| `collections.deque` | `appendleft` / `popleft` | `O(1)` | `O(1)` | Doubly-linked block queue |
| `heapq` | `heappush` / `heappop` | `O(log n)` | `O(log n)` | Min-heap binary tree |
| `heapq` | `heapify(arr)` | `O(n)` | `O(n)` | In-place bottom-up |
| `bisect` | `bisect_left(arr, x)` | `O(log n)` | `O(log n)` | Requires sorted `arr` |

---

## 2. Average vs. Worst-Case vs. Amortized
- **Average Case:** Expected cost over typical inputs (e.g., `dict` lookup is `O(1)` average, though theoretical worst-case hash collision is `O(n)`).
- **Amortized:** Occasional expensive operation spread over many cheap ones (e.g., `list.append()` resizes occasionally, averaging `O(1)` per append).
- **Auxiliary Space vs. Total Space:** Auxiliary space excludes the input itself; remember to count **recursion call stack** (`O(h)` for tree height `h`, `O(n)` for skewed trees).
