#!/usr/bin/env python3
"""Writes the cold email formula entry text to /output/entry.txt (or argv[1])."""
import os
import sys

ENTRY = """SUBJECTS (pick one)
1. [Name], one idea for [Company]
2. [Result] without [pain]?
3. Saw [trigger] - worth 15 min?
4. How [peer company] got [result]

EMAIL
Hi [Name],
Saw [specific trigger: new hire/launch/post] at [Company] - congrats. Teams at your stage often lose [hours/$] to [pain point]. [Product] helps [role] [outcome] by [mechanism in 5 words]. [Peer company] saw [metric + timeframe], without [common tradeoff].
Worth a look? Reply "yes" and I'll send two times for a 15-minute call. If it's not a priority, reply "no" and I'll close the loop.
- [Your name], [Title]

FOLLOW-UP (3 days later)
Hi [Name], one new angle: [useful stat/resource] on [pain point]. If [outcome] matters this quarter, I can show the 3 steps [peer company] used in 15 minutes. Reply "send" and I'll share them. Wrong person? Point me to who owns [area].
- [Your name]
"""


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
