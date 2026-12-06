import sys
import time
from copy import deepcopy
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from helpers.day_helpers import get_current_day, read_input
from helpers.logic_helpers import print_map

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
    id_connections = {}
    for line in data:
        # 5-7,6,2
        curr_id, connected = line.split("-")
        connected = connected.split(",")
        id_connections.setdefault(curr_id, []).extend(connected)
        for c in connected:
            id_connections.setdefault(c, []).append(curr_id)
    
    removable_ids = deepcopy(id_connections)
    while len(removable_ids.keys()) > 1:
        removed_ids = []
        for curr_id in list(removable_ids.keys()):
            connections = removable_ids[curr_id]
            
            if len(connections) <= 2:
                removed_ids.append(curr_id)
        
        for removed_id in removed_ids:
            for con in removable_ids[removed_id]:
                removable_ids[con].remove(removed_id)
            
            del removable_ids[removed_id]
            

    result_part_1 = list(removable_ids.keys())[0]
    
    return result_part_1, result_part_2


# boilerplate running code
def run_and_print(day, input_data):
    # solve the puzzle with time measurement
    start_time = time.perf_counter()
    result_part_1, result_part_2 = solve(input_data)
    time_taken = time.perf_counter() - start_time

    # print the results
    print(f"--- Day {day}: ---")
    print(f"Part 1: {result_part_1}") # 1657
    print(f"Part 2: {result_part_2}")
    print(f"Duration: {time_taken:.6f} seconds")

if __name__ == "__main__":
    # read the current day input
    curr_day = get_current_day(__file__)
    is_test = len(sys.argv) > 1 and sys.argv[1] == "test"
    curr_input = read_input(curr_day, split_lines=SPLIT_LINES, create_map=CREATE_MAP, test=is_test)
    
    # run the puzzle and print the results
    run_and_print(curr_day, curr_input)
