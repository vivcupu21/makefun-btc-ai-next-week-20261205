# SPDX-License-Identifier: MIT
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single-sentence prediction to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. No network, no files read beyond this script.
"""

import os

# One punchy sentence: bold, specific, funny, on subject.
ENTRY = (
    "Next week Bitcoin smashes through $120,000 because an AI agent bought "
    "the dip with its owner's rent money, dumped it all at the top three "
    "seconds later, and then blamed the entire rally on a rounding error."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit("entry must be 1-280 characters, got %d" % len(text))
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
