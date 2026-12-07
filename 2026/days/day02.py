from utils.loader import load_text
WAYPOINT_ORDER = list('roygbv')

def part1(data):
    distance = 0
    for instruction in data:
        while WAYPOINT_ORDER[distance % len(WAYPOINT_ORDER)] != instruction:
            distance += 1
        distance += 1
    return distance - 1



def part2(data):
    pass

def solve():
    data = load_text(2)
    return part1(data), part2(data)
