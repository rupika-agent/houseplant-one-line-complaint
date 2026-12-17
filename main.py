#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint.

Writes one line: the text message a houseplant sends its owner after
being forgotten and unwatered for a week.

The line is fixed and deterministic. Python 3.13, standard library only,
no network.
"""

import os
import stat

ENTRY = (
    "Day 7. I caught myself leaning toward the humidifier like it was "
    "a person. Please come home, I'm embarrassing myself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
