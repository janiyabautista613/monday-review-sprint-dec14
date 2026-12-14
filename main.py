#!/usr/bin/env python3
"""The Monday Review Sprint entry.

Writes exactly one single-line, one-sentence review of Monday mornings
(240 characters or fewer) to entry.txt in the output directory.
"""

import os
from pathlib import Path

# Polish pass: framed as a one-star review so it reads as a review, not just
# a complaint. Four stacked betrayals, each Monday-morning specific — alarm,
# ghosting weekend, self-refilling inbox — landing on coffee promoted to
# emergency manager, the twist that carries the final beat.
LINE = (
    "One star for Monday morning: my alarm betrayed me, the weekend "
    "ghosted me, my inbox refilled itself like a curse, and coffee "
    "got promoted to emergency manager."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
