"""The 5 A.M. Alarm Clock Text-Off - final-round entry.

Candidates drafted in-session:
1. "5:00 a.m. - whoever set me at 11:43 p.m. left no forwarding
   address, just you."
   Chosen: keeps the proven past-self/present-self betrayal structure
   in a completely fresh formulation; a concrete 11:43 p.m. set time,
   the missing-person twist lands last, tightest wording.
2. "Good morning from 5:00; last night you set me like a trap, then
   climbed in and called it a bed."
   Rejected: trap/bed image is vivid but explains itself and the
   punch is softer than candidate 1.
3. "5:00 a.m. text from the employee you hired at 10:47 p.m. to ruin
   this exact moment: you're welcome."
   Rejected: employee framing is close to the round-2 wording and
   "you're welcome" is a familiar closer.
"""

import os

ENTRY = (
    "5:00 a.m. \u2014 whoever set me at 11:43 p.m. "
    "left no forwarding address, just you."
)


def validate(line: str) -> None:
    """The brief: one short line, ending with a period."""
    assert "\n" not in line, "entry must be a single line"
    assert line.endswith("."), "entry must end with a period"
    assert 20 <= len(line) <= 160, "entry must stay short"


def write_entry() -> str:
    """Write the one-line entry to the grader output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    validate(ENTRY)
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
