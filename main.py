import argparse
import os
import subprocess
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent
from helpers import day_helpers

load_dotenv(PROJECT_ROOT / ".env")

INPUTS_FOLDER = PROJECT_ROOT / "inputs"
DAYS_FOLDER = PROJECT_ROOT / "days"
TEMPLATE_FILE = PROJECT_ROOT / "template" / "template.py"
YEAR = 2026
MIN_DAY = 1
MAX_DAY = 25


def create_day(day, year=YEAR, force=False):
    """
    Prepares all needed files for a new day.
        - `dayX.py` in the `days` folder with the template content from `template/template.py`
        - `dayX.txt` in the `inputs` folder
    """
    input_file_path = INPUTS_FOLDER / f"day{day}.txt"
    day_file_path = DAYS_FOLDER / f"day{day}.py"
    template = day_helpers.read_file(TEMPLATE_FILE)

    if day_file_path.exists() and not force:
        print(f"Skipped existing file: {day_file_path}")
    else:
        day_helpers.create_file(day_file_path, template, overwrite=force)
        print(f"Created {day_file_path}")

    if input_file_path.exists() and not force:
        print(f"Skipped existing file: {input_file_path}")
    else:
        session_token = os.getenv("SESSION_TOKEN")
        if not session_token:
            raise SystemExit("ERROR: SESSION_TOKEN not found in .env; input file was not changed.")
        else:
            try:
                input_data = day_helpers.download_input(year, day, session_token)
                input_file_path.write_text(input_data, encoding="utf-8")
                print(f"Downloaded and created {input_file_path}")
            except (OSError, requests.RequestException) as error:
                raise SystemExit(f"ERROR: Could not download input for day {day}; input file was not changed. {error}")


def run_day(day, test=False):
    """
    Runs the code of a specific day with the day input or the test input.
    """
    # set the file paths
    day_file = DAYS_FOLDER / f"day{day}.py"

    # check if the day file exists
    if not day_file.exists():
        raise SystemExit(f"ERROR: Day {day} not found.")

    command = [sys.executable, str(day_file)]
    if test:
        command.append("test")
    return subprocess.run(command, cwd=DAYS_FOLDER, check=False).returncode


def parse_args():
    parser = argparse.ArgumentParser(description="Create and run Advent of Code solutions.")
    subparsers = parser.add_subparsers(dest="command")

    create_parser = subparsers.add_parser("create", help="create solution and input files for a specific day: create <day> [--force]")
    create_parser.add_argument("day", type=int, help="day number")
    create_parser.add_argument("--force", action="store_true", help="overwrite existing files")

    run_parser = subparsers.add_parser("run", help="run a specific day's solution: run <day> [--test]")
    run_parser.add_argument("day", type=int, help="day number")
    run_parser.add_argument("--test", action="store_true", dest="test_flag", help="use 'test.txt' input file instead of the current day input file")
    args = parser.parse_args()
    if args.command is None:
        parser.print_help()
        return None
    return args


def main():
    args = parse_args()
    if args is None:
        return 0
    if not MIN_DAY <= args.day <= MAX_DAY:
        print(f"Day must be between {MIN_DAY} and {MAX_DAY}.", file=sys.stderr)
        return 2
    if args.command == "create":
        create_day(args.day, force=args.force)
        return 0
    if args.command == "run":
        return run_day(args.day, test=args.test_flag)


if __name__ == "__main__":
    sys.exit(main())