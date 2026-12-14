from pathlib import Path
import json

PARENT_DIR = Path(__file__).resolve().parents[1]
INPUT_DIR = Path(PARENT_DIR, "inputs")

_use_test_input = False


def set_test_mode(enabled: bool) -> None:
    global _use_test_input
    _use_test_input = enabled


def is_test_mode() -> bool:
    return _use_test_input


def load_input(day: int) -> str:
    """
    Load the raw input file as a single string.
    """
    filename = f"day{day:02}_test.txt" if _use_test_input else f"day{day:02}.txt"
    path = Path(INPUT_DIR, filename)
    return path.read_text().rstrip("\n")


def load_tests(day: int, part: int) -> list[tuple[str, str]]:
    """
    Load test input blocks.
    """
    path = Path(INPUT_DIR, f"day{day:02}_part{part}_tests.json")
    if not path.exists():
        return []

    data = json.loads(path.read_text())
    test_cases: list[tuple[str,str]] = []

    for test in data.get(f"part{part}", []):
        test_cases.append((test["text"], test["expected"]))

    return test_cases


def format_test_results(part: int, fn, tests: list[tuple[str, str]]) -> str:
    """Format test outputs for a single part.

    Args:
        part: Puzzle part number (1 or 2).
        fn: Solver function taking a test input string and returning an answer.
        tests: Sequence of `(test_input, expected)` pairs for the part.

    Returns:
        A formatted multi-line string listing `expected` and `actual` per test.
    """
    if not tests:
        return f"Part {part}: (no tests)"

    lines = [f"Part {part}:"]
    for idx, (test_input, expected) in enumerate(tests, start=1):
        actual = str(fn(test_input))
        lines.append(f"  Test {idx}:")
        lines.append(f"    expected: {expected}")
        lines.append(f"    actual  : {actual}")
    return "\n".join(lines)


def to_lines(text: str, strip: bool = True) -> list[str]:
    """
    Convert given text into a list with one element per row.
    strip=True removes trailing newlines and spaces.
    """
    lines = text.splitlines()
    if strip:
        return [line.strip() for line in lines]
    return lines


def to_grid(text: str, strip: bool = True) -> list[list[str]]:
    """
    Convert given text into a 2D grid of single characters per cell.
    strip=True removes trailing newlines and spaces on each row.
    """
    return [list(line) for line in to_lines(text, strip=strip)]
