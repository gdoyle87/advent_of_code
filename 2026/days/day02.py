from utils.loader import load_text
from collections import Counter

BUFFER = 'roygbv'
BUFFER_MAPPING = {ch: idx for idx, ch in enumerate(BUFFER)}

def part1(data):
    pos = BUFFER_MAPPING[BUFFER[0]]
    distance = 0
    for instruction in data:
        next_pos = BUFFER_MAPPING[instruction]
        distance += (next_pos - pos - 1) % len(BUFFER) + 1
        pos = next_pos
    return distance



def part2(data):
    new_instructions = [] 
    distances = [0] * len(BUFFER)
    counts = [0] * len(BUFFER)
    for instruction in data:
        counts[BUFFER_MAPPING[instruction]] += 1

    current_instruction = BUFFER[0]
    prev_instruction = None # to force first distance calculation

    while any(counts):
        # update distances if the most recent instruction has changed
        if prev_instruction != current_instruction:
            distances = compute_distances(current_instruction, counts)
        prev_instruction = current_instruction

        max_distance_idx = distances.index(max(distances))
        current_instruction = BUFFER[max_distance_idx]
        new_instructions.append(current_instruction)
        counts[max_distance_idx] -= 1

        # update distances if the count is now 0
        if counts[max_distance_idx] == 0:
            distances[max_distance_idx] = 0

    print(''.join(new_instructions))
    return part1(''.join(new_instructions))


def compute_distances(pos: str, counts: list) -> list[int]:
    distances = [] 
    pos_idx = BUFFER_MAPPING[pos]
    for i in range(len(BUFFER)):
        # subtract an additional 1 to make sure that the current position 
        # is considered the ending point of the distance calculation
        if counts[i] == 0:
            distances.append(0)
        else:
            distance = (i - pos_idx - 1) % len(BUFFER)
            distances.append(distance + 1) # Add 1 to make sure distance is at least 1
    return distances


def solve():
    data = load_text(2)
    return part1(data), part2(data)
