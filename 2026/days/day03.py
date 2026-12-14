from utils.loader import load_lines

def part1(data):
    print(f"Number of rows: {len(data)}")
    print(f"Number of columns: {len(data[0])}")
    
    max_y = len(data)
    squares_found = 0

    # Loop through each row
    for row in range(0, max_y):
        # Collect indicies of all trees in this row
        tree_indices = [i for i, char in enumerate(data[row]) if char == '#']
        print(f"Row {row}: Tree indices: {tree_indices}")



def part2(data):
    pass

def solve():
    data = load_lines(3)
    return part1(data), part2(data)
