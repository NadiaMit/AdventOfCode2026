import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from helpers.day_helpers import get_current_day, read_input
from helpers.logic_helpers import print_map

# constants for input reading, change if other setup is needed
SPLIT_LINES=True
CREATE_MAP=True

# ---------------------------------------------------------
# PUZZLE SOLUTION
# ---------------------------------------------------------
def solve(data):
    """Return both puzzle answers from one shared input pass."""
    result_part_1 = 0
    result_part_2 = 0
    
    # Solve puzzle here    
    for y in range(len(data)):
        for x in range(len(data[0])):
            if data[y][x] == "#":
                for i in range(y+1, len(data)):
                    if data[i][x] == "#":
                        distance = i - y
                        if x + distance < len(data[0]) and data[y][x+distance] == "#" and data[i][x+distance] == "#":
                            result_part_1 += 1
    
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
    print(f"Part 2: {result_part_2}")
    print(f"Duration: {time_taken:.6f} seconds")

if __name__ == "__main__":
    # read the current day input
    curr_day = get_current_day(__file__)
    is_test = len(sys.argv) > 1 and sys.argv[1] == "test"
    curr_input = read_input(curr_day, split_lines=SPLIT_LINES, create_map=CREATE_MAP, test=is_test)
    
    # run the puzzle and print the results
    run_and_print(curr_day, curr_input)
