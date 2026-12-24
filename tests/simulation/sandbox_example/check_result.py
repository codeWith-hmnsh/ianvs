"""
Check the leaderboard of the sandbox example: each test case must end with the status its
`mode` hyperparameter stands for. Run it from the Ianvs root, after the example.
"""

import csv
import sys

RANK_FILE = "workspace/sandbox_example/sandbox_example/rank/all_rank.csv"
EXPECTED = {"ok": "SUCCESS", "oom": "OOM_FAILURE", "fail": "EXEC_FAILURE"}


def main(rank_file=RANK_FILE):
    """compare the statuses with the expected ones; the exit code is 1 if they differ."""
    with open(rank_file, encoding="utf-8") as file:
        statuses = {row["basemodel-mode"]: row["status"] for row in csv.DictReader(file)}
    for mode in sorted({*EXPECTED, *statuses}):
        print(f"mode={mode}: expected {EXPECTED.get(mode)}, got {statuses.get(mode)}")
    return int(statuses != EXPECTED)


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
