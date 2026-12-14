from utils.loader import load_lines

def part1(data):
    print(f"Number of rows: {len(data)}")
    print(f"Number of columns: {len(data[0])}")
    
    max_y = len(data)
    squares_found = 0

    # Loop through each row
    for row in range(0, max_y):
        # Collect indicies of all trees in this row
        tree_indices = [idx for idx, char in enumerate(data[row]) if char == '#']
        print(f"Row {row}: Tree indices: {tree_indices}")
        
        for i in range(len(tree_indices) - 1):
            for j in range(i + 1, len(tree_indices)):
                distance = tree_indices[j] - tree_indices[i]
                print(f"Distance between tree at index {tree_indices[i]} and"
                      f" tree at index {tree_indices[j]}: {distance}")

                print(f"Row {row} + distance {distance} = {row + distance}, max_y = {max_y}")
                if row + distance < max_y:
                    print("   Valid distance")
                else:
                    print("   Invalid distance")





def part2(data):
    pass

def solve():
    data = load_lines(3)
    return part1(data), part2(data)
