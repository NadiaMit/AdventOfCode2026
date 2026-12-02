import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from helpers.day_helpers import get_current_day, read_input

# constants for input reading, change if other setup is needed
SPLIT_LINES=True
CREATE_MAP=False

# ---------------------------------------------------------
# PUZZLE SOLUTION
# ---------------------------------------------------------
dist = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6
}

total = 6

def get_distance(start, goal):
    result = goal - start
    if start >= goal:
        result += total
    return result

def solve(data):
    """Return both puzzle answers from one shared input pass."""
    result_part_1 = 0
    result_part_2 = 0
    
    # Solve puzzle here
    program = data[0]
    start = dist['r']
    
    for x in program:
        goal = dist[x]
        
        result_part_1 += get_distance(start, goal)
        start = goal

    curr = 'r'
    for val in ['r', 'v', 'b', 'g', 'y', 'o']:
        count = program.count(val)
        distance = get_distance(dist[curr], dist[val])
        
        if count == 0:
            continue
        
        result_part_2 += distance + ((count - 1) * total)
        curr = val
    
    return result_part_1, result_part_2


# boilerplate running code
def run_and_print(day, input_data):
    # solve the puzzle with time measurement
    start_time = time.perf_counter()
    result_part_1, result_part_2 = solve(input_data)
    time_taken = time.perf_counter() - start_time

    # print the results
    print(f"--- Day {day}: ---")
    print(f"Part 1: {result_part_1}") # 3546
    print(f"Part 2: {result_part_2}") # 5761
    print(f"Duration: {time_taken:.6f} seconds")

if __name__ == "__main__":
    # read the current day input
    curr_day = get_current_day(__file__)
    is_test = len(sys.argv) > 1 and sys.argv[1] == "test"
    curr_input = read_input(curr_day, split_lines=SPLIT_LINES, create_map=CREATE_MAP, test=is_test)
    
    # run the puzzle and print the results
    run_and_print(curr_day, curr_input)
