# Contributing to LEET_CODE 2.0

Contributions that improve explanations, add edge-case tests, or strengthen Python implementations are welcome!

## Conventions
1. **File Naming (`solutions/`):**
   - Use zero-padded 4-digit LeetCode numbers and `snake_case`: `solutions/<difficulty>/<NNNN>_<problem_name>.py` (e.g., `solutions/easy/0001_two_sum.py`).
2. **Docstrings & Complexity:**
   - Every Python solution must include a clear docstring with **Time Complexity** and **Space Complexity**.
   - Keep type hints accurate (`list[int]`, `str`, `Optional[TreeNode]`, etc.).
3. **Testing (`tests/`):**
   - Every new solution must have at least one unit test and boundary/edge-case tests in `tests/`.
   - Run `pytest -q` and `python scripts/validate_solutions.py` before opening a PR.
4. **No Unattributed Copies & Zero Secrets:**
   - Write original explanations in your own words. Never commit API keys, tokens, or `.env` files.
