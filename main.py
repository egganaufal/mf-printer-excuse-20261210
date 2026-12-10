#!/usr/bin/env python3
"""The Printer Excuse Open entry.

Writes one excuse line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set, for local testing). Deterministic, stdlib only,
no network.
"""

import os
from pathlib import Path

# Revised: "stopped working" was flat, so the punchline now lands at the
# end as a vow of silence, "Funny how" gives it a blurted-out voice, and
# "one-page" sharpens the unfairness against the 200 flyers.
LINE = (
    "Funny how it printed 200 bake-sale flyers all morning, then took a "
    "vow of silence five minutes before my one-page contract was due."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
