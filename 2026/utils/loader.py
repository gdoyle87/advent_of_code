from pathlib import Path

PARENT_DIR = Path(__file__).resolve().parents[1]
INPUT_DIR = Path(PARENT_DIR, "inputs")
DELIMITER = "==="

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


def load_tests(day: int) -> list[str]:
    """
    Load test input blocks separated by DELIMITER as a list of raw strings.
    """
    raw = load_input(day)
    if not raw:
        return []
    return raw.split(f"\n{DELIMITER}\n")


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
