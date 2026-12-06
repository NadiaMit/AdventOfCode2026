import re
import sys
import time
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from helpers.day_helpers import get_current_day, read_input

# constants for input reading, change if other setup is needed
SPLIT_LINES=True
CREATE_MAP=False

# ---------------------------------------------------------
# PUZZLE SOLUTION
# ---------------------------------------------------------

def press_button(value: int, button: str) -> int:
    # case [A]
    match = re.match(r"\[(\d)\]", button)
    if match:
        return int(str(value) + match.group(1))
    
    # case [*A]
    match = re.match(r"\[\*(\d)\]", button)
    if match:
        return value * int(match.group(1))
    
    # case [/A]
    match = re.match(r"\[\/(\d)\]", button)
    if match:
        return value // int(match.group(1))
    
    # case [A->B]
    match = re.match(r"\[(\d)->(\d)\]", button)
    if match:
        return int(str(value).replace(match.group(1), match.group(2)))
    
    # case [oct]
    if button == "[oct]":
        return int(oct(value)[2:])  # convert to octal and remove '0o' prefix
    
    # case [bksp]
    if button == "[bksp]":
        if value < 10:
            return 0
        return int(str(value)[:-1])
    
    return value

def solve(data):
    """Return both puzzle answers from one shared input pass."""
    result_part_1 = 0
    result_part_2 = 0
    
    # Solve puzzle here
    distinct_numbers = set()
    button_combinations = {}
    buttons = data[0].split(" ")
    
    for i in range(1, 4):
        for combo in product(buttons, repeat=i):
            # only one button -> calculate the value and store it
            if i == 1:
                new_value = press_button(0, combo[0])
                distinct_numbers.add(new_value)
                button_combinations[combo[0]] = new_value
                continue
            
            # multiple buttons -> take the first part of the combination and add the new one
            first_part = " ".join(combo[:i-1])
            new_part = combo[i-1]
            old_value = button_combinations.get(first_part, 0)

            new_value = press_button(old_value, new_part)
            distinct_numbers.add(new_value)
            button_combinations[" ".join(combo)] = new_value
            
    result_part_1 = sum(distinct_numbers)
    
    
    # clean out the combinations
    clean_combinations = {}
    for combo, value in button_combinations.items():
        if combo.count(" ") < 2:
            continue
        if value >= 10_000 or value <= 0:
            continue
        if combo.startswith("[oct]") or combo.startswith("[bksp]"):
            continue
        
        # needs to start with [A] or [A->B] otherwise combination can be remade with other buttons
        match = re.match(r"\[(\d)\]", combo.split(" ")[0])
        if not match:
            match = re.match(r"\[(\d)->(\d)\]", combo.split(" ")[0])
            if not match or match.group(1) != "0":
                continue
            
        
        clean_combinations[combo] = value

    # keep on going until we have no more combinations to process
    while len(clean_combinations.keys()) > 0:
        new_combinations = {}
        
        for combo, value in clean_combinations.items():
            for button in buttons:
                new_combo = combo + " " + button
                new_value = press_button(value, button)
                
                if new_value in distinct_numbers or new_value >= 10_000 or new_value <= 0:
                    continue
                
                distinct_numbers.add(new_value)
                new_combinations[new_combo] = new_value
            
        clean_combinations = new_combinations
    
    result_part_2 = sum(distinct_numbers)
    
    return result_part_1, result_part_2


# boilerplate running code
def run_and_print(day, input_data):
    # solve the puzzle with time measurement
    start_time = time.perf_counter()
    result_part_1, result_part_2 = solve(input_data)
    time_taken = time.perf_counter() - start_time

    # print the results
    print(f"--- Day {day}: ---")
    print(f"Part 1: {result_part_1}") # 17661
    print(f"Part 2: {result_part_2}") # 42533537
    print(f"Duration: {time_taken:.6f} seconds")

if __name__ == "__main__":
    # read the current day input
    curr_day = get_current_day(__file__)
    is_test = len(sys.argv) > 1 and sys.argv[1] == "test"
    curr_input = read_input(curr_day, split_lines=SPLIT_LINES, create_map=CREATE_MAP, test=is_test)
    
    # run the puzzle and print the results
    run_and_print(curr_day, curr_input)
