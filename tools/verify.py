"""Prove the autograders work: tests PASS with every solution and FAIL with every untouched starter.

Usage:  python tools/verify.py

It works on a temporary COPY of the repo, so your own starter.py files are never touched.
For each lesson it (1) copies solution.py over starter.py and expects every test to pass, then
(2) runs the original starter.py and expects every test to fail (so no free marks for doing nothing).
"""

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_pytest(workdir, lesson_dir):
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", str(lesson_dir), "-p", "no:cacheprovider"],
        cwd=workdir,
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout + proc.stderr


def count(output, word):
    match = re.search(rf"(\d+) {word}", output)
    return int(match.group(1)) if match else 0


def main():
    problems = []
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "repo"
        shutil.copytree(
            ROOT, work, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", "venv*", ".venv")
        )
        for lesson in sorted((work / "lessons").iterdir()):
            starter, solution = lesson / "starter.py", lesson / "solution.py"
            original = starter.read_text(encoding="utf-8")

            code, out = run_pytest(work, lesson)
            passed, failed = count(out, "passed"), count(out, "failed")
            ok_starter = code != 0 and passed == 0 and failed > 0
            print(f"{lesson.name:40} starter : {failed} failed, {passed} passed -> {'OK' if ok_starter else 'BAD'}")
            if not ok_starter:
                problems.append(f"{lesson.name}: untouched starter should fail every test")

            shutil.copyfile(solution, starter)
            code, out = run_pytest(work, lesson)
            passed, failed = count(out, "passed"), count(out, "failed")
            ok_solution = code == 0 and failed == 0 and passed > 0
            print(f"{'':40} solution: {passed} passed, {failed} failed -> {'OK' if ok_solution else 'BAD'}")
            if not ok_solution:
                problems.append(f"{lesson.name}: solution should pass every test\n{out}")
            starter.write_text(original, encoding="utf-8")

    if problems:
        print("\nPROBLEMS:\n" + "\n".join(problems))
        return 1
    print("\nAll lessons verified: solutions pass, starters fail.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
