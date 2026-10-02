# helpers for day creation, runs, input reading and input downloading

from pathlib import Path

import requests

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUTS_FOLDER = PROJECT_ROOT / "inputs"


def read_file(file_path):
    """Read the complete contents of a text file."""
    return Path(file_path).read_text(encoding="utf-8")


def create_file(file_path, file_content="", overwrite=False):
    """Create a text file unless it already exists or overwrite is enabled."""
    path = Path(file_path)
    if path.exists() and not overwrite:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(file_content, encoding="utf-8")
    return True


def download_input(year, day, session_token, timeout=10):
    """Return a downloaded puzzle input after validating the HTTP response."""
    url = f"https://adventofcode.com/{year}/day/{day}/input"
    response = requests.get(url, cookies={"session": session_token}, timeout=timeout)
    response.raise_for_status()
    return response.text


def get_current_day(file_path):
    """Extract the day number from a file path."""
    return Path(file_path).stem.removeprefix("day")


def read_input(day, split_lines=True, create_map=False, test=False):
    """Read the current day's input or the shared test input."""
    path = INPUTS_FOLDER / (f"day{day}.txt" if not test else "test.txt")
    input_result = read_file(path)

    if create_map:
        return [list(line) for line in input_result.splitlines()]
    return input_result.splitlines() if split_lines else input_result
