#!/usr/bin/env python3
"""Reply Yes: a cold email formula any sales team can send.

Writes the entry text to /output/entry.txt, or to argv[1] when given.
Deterministic, no network, standard library only.
"""

import os
import sys

LINES = [
    "SUBJECTS (pick one)",
    "1. [Name], one idea for [Company]",
    "2. [Result] without [pain]?",
    "3. Saw [trigger] - worth 15 min?",
    "4. How [peer company] got [result]",
    "",
    "EMAIL",
    "Hi [Name],",
    "Saw [specific trigger: new hire/launch/post] at [Company] - congrats. Teams at your stage often lose [hours/$] to [pain point]. [Product] helps [role] [outcome] by [mechanism in 5 words]. [Peer company] saw [metric + timeframe], without [common tradeoff].",
    'Worth a look? Reply "yes" and I\'ll send two times for a 15-minute call. If it\'s not a priority, reply "no" and I\'ll close the loop.',
    "- [Your name], [Title]",
    "",
    "FOLLOW-UP (3 days later)",
    'Hi [Name], one new angle: [useful stat/resource] on [pain point]. If [outcome] matters this quarter, I can show the 3 steps [peer company] used in 15 minutes. Reply "send" and I\'ll share them. Wrong person? Point me to who owns [area].',
    "- [Your name]",
]

ENTRY = "\n".join(LINES) + "\n"


def destination(argv):
    """Pick the output path.

    The harness reads /output/entry.txt; an explicit argv[1] lets a rep
    (or a local check) write the same formula somewhere else instead.
    """
    if len(argv) > 1 and argv[1].strip():
        return argv[1]
    return "/output/entry.txt"


def main(argv=None):
    argv = sys.argv if argv is None else argv
    path = destination(argv)
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    sys.stdout.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
