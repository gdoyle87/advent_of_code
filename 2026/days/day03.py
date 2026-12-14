from utils.loader import is_test_mode, load_input, load_tests, to_grid, to_lines

def part1(data):
    print(f"Number of rows: {len(data)}")
    print(f"Number of columns: {len(data[0])}")
    
    max_y = len(data)
    num_squares_found = 0

    # Loop through each row
    for row in range(0, max_y):
        # Collect indicies of all trees in this row
        tree_indices = [idx for idx, char in enumerate(data[row]) if char == '#']
        print(f"Row {row}: Tree indices: {tree_indices}")
        
        # loop through each pair of trees in a row (where j > i)
        for i in range(len(tree_indices) - 1):
            for j in range(i + 1, len(tree_indices)):
                distance = tree_indices[j] - tree_indices[i]
                print(f"Distance between tree at index {tree_indices[i]} and"
                      f" tree at index {tree_indices[j]}: {distance}")

                print(f"Row {row} + distance {distance} = {row + distance}, max_y = {max_y}")
                if row + distance < max_y:
                    print("   Valid distance")
                    # check if there are trees in the (row + distance) row at
                    # the same indices
                    if (data[row + distance][tree_indices[i]] == '#' and
                        data[row + distance][tree_indices[j]] == '#'):
                        print(f"   Found square with corners at "
                              f"({row}, {tree_indices[i]}), "
                              f"({row}, {tree_indices[j]}), "
                              f"({row + distance}, {tree_indices[i]}), "
                              f"({row + distance}, {tree_indices[j]})")
                        num_squares_found += 1
                else:
                    print("   Invalid distance")

    return num_squares_found




def part2(data):
    pass

def solve():
    if is_test_mode():
        tests = load_tests(3)
        return [part1(t) for t in tests], [part2(t) for t in tests]
    else: 
        data = load_input(3)
        return part1(data), part2(data)
    return part1(data), part2(data)
