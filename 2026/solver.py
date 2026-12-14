import argparse
import importlib
import logging
from pathlib import Path

from utils.loader import set_test_mode, is_test_mode

BASE_DIR = Path(__file__).resolve().parent
DAYS_DIR = Path(BASE_DIR, "days")

def configure_logging(debug: bool) -> None:
    """Configure logging settings."""
    log_level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

def run_day(day: int) -> None:
    """Import days.dayXX and run its solve() function."""
    module_name = f"days.day{day:02}"
    module_path = Path(DAYS_DIR, f"day{day:02}.py")
    if not module_path.exists():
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
    for path in sorted(DAYS_DIR.glob("day*.py")):
        day_num = int(path.stem.removeprefix("day"))
        run_day(day_num)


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
    parser.add_argument(
        "-d",
        "--debug",
        action="store_true",
        help="Enable debug log output.",
            )

    args = parser.parse_args(argv)
    configure_logging(args.debug)
    set_test_mode(args.test)

    if args.day is None:
        run_all_days()
    else:
        run_day(args.day)
    return 0


if __name__ == "__main__":
    raise SystemExit(main()) 
