"""Print a summary of executable solutions by difficulty."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS_DIR = ROOT / "solutions"


def main() -> None:
    total = 0
    for diff in ("easy", "medium", "hard"):
        files = [f for f in (SOLUTIONS_DIR / diff).glob("*.py") if f.name != "__init__.py"]
        total += len(files)
        print(f"{diff.capitalize():8s}: {len(files)}")
    print(f"Total   : {total}")


if __name__ == "__main__":
    main()
