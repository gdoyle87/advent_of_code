from utils.loader import load_lines
from collections import Counter
import math

def part1(data):
    # counter to count things, most_common returns sorted list, list comprehension to 
    # keep only the data and discard the count, and math.prod to multiply them.
    return math.prod([item for item, _ in Counter(int(x) for x in data).most_common(3)])

def part2(data):
    # most_common returns a sorted list, so slicing that result to get least common elements.
    return math.prod([item for item, _ in Counter(int(x) for x in data).most_common()[:-4:-1]])

def solve():
    data = load_lines(1)
    return part1(data), part2(data)
