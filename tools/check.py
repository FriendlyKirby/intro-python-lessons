"""Friendly test runner.  Usage:  python tools/check.py 3      (or: python tools/check.py loops)

Finds the lesson folder that matches the number or word and runs its tests.
Without an argument it lists the lessons.
"""

import subprocess
import sys
from pathlib import Path

LESSONS = Path(__file__).resolve().parent.parent / "lessons"


def main(argv):
    folders = sorted(p for p in LESSONS.iterdir() if p.is_dir())
    if len(argv) < 2:
        print("Pick a lesson:")
        for folder in folders:
            print("  ", folder.name)
        print("Example: python tools/check.py 3")
        return 0
    query = argv[1].lower().zfill(2) if argv[1].isdigit() else argv[1].lower()
    matches = [f for f in folders if query in f.name.lower()]
    if len(matches) != 1:
        print(f"I couldn't find exactly one lesson matching {argv[1]!r}. Run without arguments to see the list.")
        return 2
    print(f"Running the tests for {matches[0].name} ...\n")
    return subprocess.call([sys.executable, "-m", "pytest", str(matches[0])])


if __name__ == "__main__":
    sys.exit(main(sys.argv))
