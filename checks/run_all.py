"""Run every finite check cited in the report and compare with the recorded output.

    python3 -I -B checks/run_all.py

Each program runs in a fresh isolated interpreter. Its output must match the
file of the same name in expected/ byte for byte. Nothing is written.
"""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PROGRAMS = ("check_main_pair", "check_error_family", "check_simple_example")


def main():
    for name in PROGRAMS:
        run = subprocess.run([sys.executable, "-I", "-B", str(HERE/(name + ".py"))],
                             capture_output=True, text=True)
        expected = (HERE/"expected"/(name + ".txt")).read_text(encoding="utf-8")
        print(f"== {name}")
        print(run.stdout, end="")
        if run.returncode != 0 or run.stderr:
            sys.exit(f"{name}: exit {run.returncode}\n{run.stderr}")
        if run.stdout != expected:
            sys.exit(f"{name}: output differs from expected/{name}.txt")
        print(f"-- {name}: output matches")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
