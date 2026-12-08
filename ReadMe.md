<!-- Progress badges to show the progress of the 2026 solutions -->

![](https://img.shields.io/badge/stars_⭐-11-yellow)
![](https://img.shields.io/badge/days_completed_📅-5-blue)
![](https://img.shields.io/badge/days_half_completed_🌗-1-white)

# Advent of Code 2026 in Python [![Python](https://skillicons.dev/icons?i=python)](https://skillicons.dev)

Solutions for Advent of Code 2026, with each puzzle kept as a small standalone script.

<!-- Progress display with completed puzzle days and links with the earned stars -->

## My Progress 11/24⭐

<!-- Template for each day:
- Day X - [Puzzle name](https://adventofcode.com/2026/day/X): ⭐⭐
-->

- Day 1 - [Dusty Shed](https://adventofcode.com/2026/day/1): ⭐⭐
- Day 2 - [Fulminating Farmland](https://adventofcode.com/2026/day/2): ⭐⭐
- Day 3 - [Foggy Forest](https://adventofcode.com/2026/day/3): ⭐⭐
- ...
- Day 5 - [Rhythmic Factory](https://adventofcode.com/2026/day/5): ⭐⭐
- Day 6 - [Obscured Airfield](https://adventofcode.com/2026/day/6): ⭐
- ...
- Day 8 - [Word Pass](https://adventofcode.com/2026/day/8): ⭐⭐

## Setup

Install the project dependencies from the repository root:

```bash
python -m pip install -r requirements.txt
```

For automatic input downloads, copy `.env.example` to `.env` and add your Advent of Code session token:

```text
SESSION_TOKEN=your_session_token_here
```

The year used for downloads is configured in `main.py`, currently set to 2026.

## Structure

- `main.py` - command-line runner for creating and running solutions
- `days/dayX.py` - standalone solution for day `X`
- `inputs/dayX.txt` - puzzle input for day `X`
- `inputs/test.txt` - example input used with `--test`
- `helpers/day_helpers.py` - file, input, download, and day-name helpers
- `helpers/logic_helpers.py` - all needed logic helpers for puzzles that will grow over time and usually are reused in multiple days
- `template/template.py` - starting point for new day solutions

Paths are resolved from the project directory, so the runner can be invoked from another working directory.

## Create a Day

Create a new solution and input file without replacing existing files:

```bash
python main.py create 5
```

Use `--force` only when intentionally replacing an existing solution and downloading fresh input:

```bash
python main.py create 5 --force
```

If `SESSION_TOKEN` is not configured, the solution file can still be created, but the input download will fail.

## Run a Day

Run a solution with its real input:

```bash
python main.py run 5
```

Run it with the example input:

```bash
python main.py run 5 --test
```

Day files can also be run directly:

```bash
python days/day5.py
python days/day5.py test
```

### Solution output

Each solution prints both answers and its execution duration, example:

```txt
--- Day 5: ---
Part 1: 12345
Part 2: 67890
Time taken: 0.1234 seconds
```
