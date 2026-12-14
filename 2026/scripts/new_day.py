#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

TEMPLATE = """\
import logging

from utils.loader import (
    format_test_results,
    is_test_mode,
    load_input,
    load_tests,
    to_lines,
    to_grid
)

log = logging.getLogger(__name__)

def part1(data):
    log.debug(f"Part 1 input length: {len(data)}")
    return

def part2(data):
    log.debug(f"Part 2 input length: {len(data)}")
    return

def solve():
    if is_test_mode():
        p1 = format_test_results(1, part1, load_tests({day}, 1))
        p2 = format_test_results(2, part2, load_tests({day}, 2))

        return f"\\n{{p1}}\\n{{p2}}", None
    else: 
        data = load_input({day})
        return part1(data), part2(data)
"""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Create day solution and input files.")
    parser.add_argument("day", type=int, help="Day number (1-12).")

    args = parser.parse_args()

    base_dir = Path(__file__).parents[1] 
    day_file = Path(base_dir,  "days",  f"day{args.day:02}.py")
    input_file = Path(base_dir, "inputs", f"day{args.day:02}.txt")
    test_input_file = Path(base_dir, "inputs", f"day{args.day:02}_test.txt")

    # Create Python file
    if day_file.exists():
        print(f"{day_file} already exists!")
    else:
        day_file.write_text(TEMPLATE.format(day=args.day))
        print(f"Created {day_file}")

    # Create input file
    if input_file.exists():
        print(f"{input_file} already exists!")
    else:
        input_file.touch()
        print(f"Created {input_file}")

    # Create test input file
    if test_input_file.exists():
        print(f"{test_input_file} already exists!")
    else:
        test_input_file.touch()
        print(f"Created {test_input_file}")

    print(f"run `python scripts/add_test.py {args.day}` to add test cases if"
          f"needed.")
    return 0

if __name__ == "__main__":
    SystemExit(main())

