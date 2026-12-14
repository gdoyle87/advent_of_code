import argparse
import json
from pathlib import Path


def read_block(label: str) -> str:
    print(f"Enter {label} (enter a line with END to finish):")
    lines: list[str] = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines)


def prompt_part() -> str:
    while True:
        choice = input("Part (1 or 2): ").strip()
        if choice in ("1", "2"):
            return f"part{choice}"
        print("Enter 1 or 2.")


def load_existing(test_file: Path) -> dict[str, list[dict[str, str]]]:
    if not test_file.exists():
        return {"part1": [], "part2": []}
    data = json.loads(test_file.read_text())
    return {
        "part1": list(data.get("part1", [])),
        "part2": list(data.get("part2", [])),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build or append to inputs/dayXX_tests.json."
    )
    parser.add_argument("day", type=int, help="Day number (1-12).")
    args = parser.parse_args(argv)

    base_dir = Path(__file__).resolve().parents[1]
    test_file = Path(base_dir, "inputs", f"day{args.day:02}_tests.json")
    test_file.parent.mkdir(parents=True, exist_ok=True)

    data = load_existing(test_file)

    while True:
        test_input = read_block("test input")
        expected = read_block("expected result")
        part_key = prompt_part()

        data[part_key].append({
            "input": test_input,
            "expected": expected,
        })

        again = input("Add another test case? [y/N]: ").strip().lower()
        if again not in ("y", "yes"):
            break

    test_file.write_text(json.dumps(data, indent=2) + "\n")
    print(f"Saved {test_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
