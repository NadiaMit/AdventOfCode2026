import math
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
def find_source_idx(destination, seed_len):
    # find the step N where the length of the string is bigger then destination
    # quadratic formula: N^2 + N - 2*(destination - seed_len) >= 0
    c = -2 * (destination - seed_len)
    step = math.ceil((-1 + math.sqrt(abs(1 - 4 * c)))/2)
    
    # previous step length = seed length + (N * (N - 1)) / 2
    prev_len = seed_len + (step * (step - 1)) // 2
    
    # source of the destination is the character at the index: 2 * step + prev_len - destination
    source = 2 * step + prev_len - destination
    
    # if the source is inside the seed, return it otherwise go back recursively until the seed source was found
    if source <= seed_len:
        return source
    else:
        return find_source_idx(source, seed_len)

def solve(data):
    """Return both puzzle answers from one shared input pass."""
    result_part_1 = ''
    result_part_2 = ''
    
    # Solve puzzle here
    seed = data[0].split('Seed: ')[1]
    pass_start = int(data[1].split('Password start: ')[1])
    pass_len = int(data[2].split('Password length: ')[1])
    seed_len = len(seed)
    
    for destination in range(pass_start, pass_start + pass_len):
        source_idx = find_source_idx(destination, seed_len)
        result_part_1 += seed[source_idx - 1]
        
        big_source_idx = find_source_idx(destination + 100000000000000, seed_len)
        result_part_2 += seed[big_source_idx - 1]
    
    return result_part_1, result_part_2


# boilerplate running code
def run_and_print(day, input_data):
    # solve the puzzle with time measurement
    start_time = time.perf_counter()
    result_part_1, result_part_2 = solve(input_data)
    time_taken = time.perf_counter() - start_time

    # print the results
    print(f"--- Day {day}: ---")
    print(f"Part 1: {result_part_1}") # cjnrskcjnpwnrwcj
    print(f"Part 2: {result_part_2}") # npwsknjnpwskcjrn
    print(f"Duration: {time_taken:.6f} seconds")

if __name__ == "__main__":
    # read the current day input
    curr_day = get_current_day(__file__)
    is_test = len(sys.argv) > 1 and sys.argv[1] == "test"
    curr_input = read_input(curr_day, split_lines=SPLIT_LINES, create_map=CREATE_MAP, test=is_test)
    
    # run the puzzle and print the results
    run_and_print(curr_day, curr_input)
