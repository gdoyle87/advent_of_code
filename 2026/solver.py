import argparse
import importlib
from pathlib import Path

from utils.loader import set_test_mode, is_test_mode

BASE_DIR = Path(__file__).resolve().parent
DAYS_DIR = Path(BASE_DIR, "days")


def run_day(day: int, silent_missing: bool = False) -> None:
    """Import days.dayXX and run its solve() function."""
    module_name = f"days.day{day:02}"
    module_path = Path(DAYS_DIR, f"day{day:02}.py")
    if not module_path.exists():
        if not silent_missing:
            print(f"Day {day} module not found at {module_path}!")
        return

    mod = importlib.import_module(module_name)
    p1, p2 = mod.solve()

    print(f"--- Day {day} ---")
    if is_test_mode() and p2 is None:
        print(p1)
        return
    print("Part 1:", p1)
    print("Part 2:", p2)
    print()


def run_all_days() -> None:
    """Run all day modules sequentially."""
    for day in range(1, 26):
        run_day(day, silent_missing=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run Advent of Code solutions.")
    parser.add_argument(
        "day",
        nargs="?",
        type=int,
        help="Day number to run (1-12). Leave empty to run all days.",
    )
    parser.add_argument(
        "-t",
        "--test",
        action="store_true",
        help="Use test inputs (dayXX_test.txt) instead of real inputs.",
    )

    args = parser.parse_args()
    set_test_mode(args.test)

    if args.day is None:
        run_all_days()
    else:
        run_day(args.day)
    return 0


if __name__ == "__main__":
    raise SystemExit(main()) 
