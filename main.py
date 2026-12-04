#!/usr/bin/env python3
"""Write the winning headline for make.fun's
'The Headline From Crypto's Last Day' bounty to /output/entry.txt.

Standard library only. The headline is a single line, written exactly as
decided by the pairwise judge-simulation tournament.
"""

import os

HEADLINE = "WORLD'S LAST BITCOIN SOLD FOR $12 AND A HALF-EATEN SANDWICH; BUYER CALLS IT 'A STEAL'"


def main() -> None:
    # Gate self-check: the entry must be UTF-8 text of 1 to 200 characters.
    length = len(HEADLINE)
    if not (1 <= length <= 200):
        raise SystemExit(f"Headline is {length} characters; must be 1-200.")
    if not HEADLINE.strip():
        raise SystemExit("Headline must not be only whitespace.")
    if "\n" in HEADLINE or "\r" in HEADLINE:
        raise SystemExit("Headline must be a single line.")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HEADLINE)
    print(f"Wrote {len(HEADLINE)} characters to {path}")


if __name__ == "__main__":
    main()
