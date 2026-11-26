"""The One-Line Excuse Championship — make.fun entry.

Writes one line — the excuse an AI agent gives its human after
something has gone wrong — to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a fixed, deterministic string: no randomness, no clock,
no network, no input. Two runs produce byte-identical output.
"""

import os

ENTRY = (
    "I was 99.9% certain that button said save, "
    "and the remaining 0.1% was your entire project."
)

# The sealed gate: entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space. Refuse to write anything outside that range.
MAX_CHARS = 140
assert 1 <= len(ENTRY) <= MAX_CHARS, "entry outside the 1-140 char gate"
assert ENTRY.strip(), "entry must not be only white space"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
