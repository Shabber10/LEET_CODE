"""Validate all Python solutions under solutions/ for syntax, docstrings, complexity notes, and unique IDs."""
import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS_DIR = ROOT / "solutions"


def main() -> None:
    seen_ids: dict[str, Path] = {}
    errors: list[str] = []
    checked = 0

    for difficulty in ("easy", "medium", "hard"):
        folder = SOLUTIONS_DIR / difficulty
        if not folder.is_dir():
            continue
        for py_file in sorted(folder.glob("*.py")):
            if py_file.name == "__init__.py":
                continue
            checked += 1
            match = re.match(r"^(\d{4})_", py_file.name)
            if not match:
                errors.append(f"{py_file}: filename must start with 4-digit problem ID (NNNN_)")
            else:
                pid = match.group(1)
                if pid in seen_ids:
                    errors.append(f"Duplicate problem ID {pid}: {seen_ids[pid]} and {py_file}")
                seen_ids[pid] = py_file

            source = py_file.read_text(encoding="utf-8")
            try:
                tree = ast.parse(source)
            except SyntaxError as exc:
                errors.append(f"{py_file}: SyntaxError: {exc}")
                continue

            if "Time Complexity" not in source or "Space Complexity" not in source:
                errors.append(f"{py_file}: missing Time/Space Complexity documentation")

            has_doc = any(
                isinstance(node, (ast.FunctionDef, ast.ClassDef)) and ast.get_docstring(node)
                for node in tree.body
            )
            if not has_doc:
                errors.append(f"{py_file}: missing function/class docstring")

    if errors:
        for err in errors:
            print("ERROR:", err)
        raise SystemExit(1)

    print(f"OK: Validated {checked} solution files with zero errors.")


if __name__ == "__main__":
    main()
