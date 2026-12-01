import sys
import time
from pathlib import Path
from collections import Counter
import math

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from helpers.day_helpers import get_current_day, read_input

# constants for input reading, change if other setup is needed
SPLIT_LINES=True
CREATE_MAP=False

# ---------------------------------------------------------
# PUZZLE SOLUTION
# ---------------------------------------------------------
def solve(data):
    """Return both puzzle answers from one shared input pass."""
    result_part_1 = 0
    result_part_2 = 0
    
    # Solve puzzle here
    data = [int(x) for x in data]
    most_common = Counter(data).most_common()
    
    # part 1
    top_3 = most_common[:3]
    result_part_1 = math.prod([x for x, _ in top_3])
    
    # part 2
    last_3 = most_common[:-3-1:-1]
    result_part_2 = math.prod([x for x, _ in last_3])
    
    return result_part_1, result_part_2


# boilerplate running code
def run_and_print(day, input_data):
    # solve the puzzle with time measurement
    start_time = time.perf_counter()
    result_part_1, result_part_2 = solve(input_data)
    time_taken = time.perf_counter() - start_time

    # print the results
    print(f"--- Day {day}: ---")
    print(f"Part 1: {result_part_1}") # 558775350
    print(f"Part 2: {result_part_2}") # 85599756
    print(f"Duration: {time_taken:.6f} seconds")

if __name__ == "__main__":
    # read the current day input
    curr_day = get_current_day(__file__)
    is_test = len(sys.argv) > 1 and sys.argv[1] == "test"
    curr_input = read_input(curr_day, split_lines=SPLIT_LINES, create_map=CREATE_MAP, test=is_test)
    
    # run the puzzle and print the results
    run_and_print(curr_day, curr_input)
