import logging

from utils.loader import (
    format_test_results,
    is_test_mode,
    load_input,
    load_tests,
    to_grid,
    to_lines,
)

log = logging.getLogger(__name__)

def part1(data):
    data = to_grid(data)
    log.debug(f"Number of rows: {len(data)}")
    log.debug(f"Number of columns: {len(data[0])}")
    
    max_y = len(data)
    num_squares_found = 0

    # Loop through each row
    for row in range(0, max_y):
        # Collect indicies of all trees in this row
        tree_indices = [idx for idx, char in enumerate(data[row]) if char == '#']
        log.debug(f"Row {row}: Tree indices: {tree_indices}")
        
        # loop through each pair of trees in a row (where j > i)
        for i in range(len(tree_indices) - 1):
            for j in range(i + 1, len(tree_indices)):
                distance = tree_indices[j] - tree_indices[i]
                log.debug(f"Distance between tree at index {tree_indices[i]} and"
                      f" tree at index {tree_indices[j]}: {distance}")

                log.debug(f"Row {row} + distance {distance} = {row + distance}, max_y = {max_y}")
                if row + distance < max_y:
                    log.debug("   Valid distance")
                    # check if there are trees in the (row + distance) row at
                    # the same indices
                    if (data[row + distance][tree_indices[i]] == '#' and
                        data[row + distance][tree_indices[j]] == '#'):
                        log.debug(f"   Found square with corners at "
                              f"({row}, {tree_indices[i]}), "
                              f"({row}, {tree_indices[j]}), "
                              f"({row + distance}, {tree_indices[i]}), "
                              f"({row + distance}, {tree_indices[j]})")
                        num_squares_found += 1
                else:
                    log.debug("   Invalid distance")

    return num_squares_found




def part2(data):
    pass

def solve():
    if is_test_mode():
        p1 = format_test_results(1, part1, load_tests(3, 1))
        p2 = format_test_results(2, part2, load_tests(3, 2))
        return f"\n{p1}\n{p2}", None
    else: 
        data = load_input(3)
        return part1(data), part2(data)
