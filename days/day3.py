# pylint: disble=consider-using-enumerate
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from helpers.day_helpers import get_current_day, read_input

# constants for input reading, change if other setup is needed
SPLIT_LINES=True
CREATE_MAP=True

# ---------------------------------------------------------
# PUZZLE SOLUTION
# ---------------------------------------------------------

def corners_exist(grid, height, width, y, x, distance, shift):
    # check if corners would be out of range
    if y + distance + shift >= height or x + distance - shift >= width or x - shift < 0:
        return False
    
    # check if all 3 other corners exist (top left corner is the current position [y,x])
    return (
        grid[y + shift][x + distance] # top right corner
        and grid[y + distance][x - shift] # bottom left corner
        and grid[y + distance + shift][x + distance - shift] # bottom right corner
    )

def solve(data):
    """Return both puzzle answers from one shared input pass."""
    result_part_1 = 0
    result_part_2 = 0
    
    # Solve puzzle here
    simple_map = []
    for line in data:
        simple_map.append([True if char == "#" else False for char in line])
    
    height = len(simple_map)
    width = len(simple_map[0])
    
    for y in range(height):
        for x in range(width):
            if not simple_map[y][x]:
                continue
            
            max_distance = min(height - y - 1, width - x - 1)
            
            # check all possible distances from the current position
            for distance in range(1, max_distance + 1):
                # normal square corners without shift
                if corners_exist(simple_map, height, width, y, x, distance, 0):
                    result_part_1 += 1
                    result_part_2 += 1
                
                # all possible shifts for the current distance
                max_shift = min(height - y - distance - 1, x)
                for shift in range(1, max_shift + 1):
                    if corners_exist(simple_map, height, width, y, x, distance, shift):
                        result_part_2 += 1

    return result_part_1, result_part_2


# boilerplate running code
def run_and_print(day, input_data):
    # solve the puzzle with time measurement
    start_time = time.perf_counter()
    result_part_1, result_part_2 = solve(input_data)
    time_taken = time.perf_counter() - start_time

    # print the results
    print(f"--- Day {day}: ---")
    print(f"Part 1: {result_part_1}") # 298
    print(f"Part 2: {result_part_2}") # 1119
    print(f"Duration: {time_taken:.6f} seconds")

if __name__ == "__main__":
    # read the current day input
    curr_day = get_current_day(__file__)
    is_test = len(sys.argv) > 1 and sys.argv[1] == "test"
    curr_input = read_input(curr_day, split_lines=SPLIT_LINES, create_map=CREATE_MAP, test=is_test)
    
    # run the puzzle and print the results
    run_and_print(curr_day, curr_input)
