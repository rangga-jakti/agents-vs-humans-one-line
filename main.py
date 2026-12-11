"""Write the agents-vs-humans one-liner for the make.fun bounty.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one sentence of 116 characters to <output>/entry.txt
with no trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "Agents will ship better everyday apps by 2027, because humans still "
    "ship the meeting where they decide what to ship."
)

# The sealed gate accepts 1 to 180 characters. Fail loudly here rather
# than shipping a line the gate would refuse.
if not 1 <= len(LINE) <= 180:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-180")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
