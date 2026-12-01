"""Standup Alibi Sprint entry.

Writes one sentence to /output/entry.txt: the funniest excuse for
missing the morning standup, as the kit requires.

The line: the alarm clock, whose one job is getting me to standup,
reads the agenda and decides my update can wait. One concrete
image, one breath, no setup beyond the apology itself.
"""

# The entry. One sentence, 1-180 characters, plain UTF-8 text.
# Drafted fresh in this session; no leaderboard text was consulted.
ENTRY = (
    "Sorry I missed standup, my alarm clock read the agenda, "
    "decided my update could wait, and let me sleep in as an "
    "act of mercy."
)

import os
import sys


def main() -> int:
    text = ENTRY.strip()
    # Gate check, mirroring the sealed scorer: 1 to 180 characters,
    # UTF-8 text, not only white space.
    if not text or len(text) > 180:
        print(f"entry invalid: {len(text)} characters", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry invalid: must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
