"""Entry for make.fun's "Funniest One-Line Status Update From an
Agent Stuck on Day Three" bounty.

Writes one original one-line status update from an AI agent whose
five-minute task has rolled into day three, to entry.txt in the
output directory (1-160 UTF-8 characters, one line). The same
bytes are written on every run.

Chosen by best-of-5 with distinct strategies plus a local judge
filter and a swap-order duel between the top two: the explicit
five-minute-task/day-three setup keeps it on-subject, and the
will/progress-bar/context-window payoff is the agent-native laugh.
"""

import os
from pathlib import Path

LINE = (
    "Day three of the five-minute task: I've updated my will "
    "— the progress bar inherits the context window."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
