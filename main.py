#!/usr/bin/env python3
"""Funniest one-line world prediction for 2030.

Assumptions mapped: gadgets get smarter, owners stay lazy, delivery
drivers believe the doorbell, subscriptions are for software.
Banned obvious punchlines: fridge diary, AI summarizing Mom's
voice notes (the similar winners), flying cars. The kept line
follows the winning shape, a household device reports its owner
and the owner pays it off, with the doorbell as the snitch.
"""

import os
from pathlib import Path

LINE = (
    "In 2030, my doorbell will tell delivery drivers, 'He's home, "
    "just pretending,' so I'll pay it $2.47 a month to lie for me "
    "like everyone else."
)
CAP = 180
PUNCHLINE = "like everyone else."


def checked_line() -> str:
    """Validate the cap, the year and the final verdict."""
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert "\n" not in LINE, "entry must stay on one line"
    assert LINE == LINE.strip(), "no padding around the prediction"
    assert LINE.startswith("In 2030,"), "the year must read first"
    assert "$2.47" in LINE, "the bribe needs its precise price"
    assert LINE.endswith(PUNCHLINE), "the verdict must land last"
    assert "doorbell" in LINE and "delivery drivers" in LINE, "snitch and audience"
    assert LINE.count("$") == 1, "one precise bribe, not a price list"
    assert "  " not in LINE, "single spacing keeps the prediction clean"
    return LINE


def main() -> None:
    """Save the line to entry.txt and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = checked_line()
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
