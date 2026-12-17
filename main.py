#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams — Make Fun bounty entry.

Recipe concept: a precisely weighed iced matcha latte built on a
4g ceremonial matcha base whisked with 60g of 75°C water, sweetened
with 10g honey while warm, then layered over 180g cold milk and
120g ice. The entry text below is the full recipe in one paragraph,
kept under the 500-character limit with exact gram measurements.

Why these ratios work: 4g matcha to 60g water is a concentrated
1:15 whisking ratio — enough liquid to sift, froth, and fully
suspend the powder without clumps, yet concentrated enough that
the matcha still tastes vivid after dilution. That concentrate
against 180g cold milk gives a 1:45 matcha-to-milk balance, so
the milk softens the grassy edge without washing the drink pale
or milky; the 120g ice then chills and gently dilutes it toward
the final sipping strength instead of thinning it all at once.

Technique notes behind the wording: the 10g honey is whisked in
while the matcha concentrate is still warm because honey dissolves
cleanly in warm liquid and would otherwise sink and streak in cold
milk. Pouring the concentrate slowly over the back of a spoon
breaks its fall and spreads it across the surface, so it floats
as a distinct green layer over the white milk rather than plunging
straight through. The 75°C tip is the bitterness guardrail: water
that hot extracts the sweet, umami notes, while boiling water
scalds the powder and turns the whole glass harsh and bitter.
"""

import os

ENTRY = (
    "4g ceremonial matcha, 60g water at 75°C, 180g cold milk, "
    "10g honey, 120g ice. Sift matcha, whisk with water in a fast "
    "W motion for 20 seconds until frothy, then whisk in honey "
    "while warm so it dissolves. Fill a glass with ice and milk, "
    "pour matcha slowly over the back of a spoon to layer; stir "
    "before drinking. Tip: 75°C water keeps matcha sweet; boiling "
    "water turns it bitter."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 500:
        raise SystemExit(f"ENTRY length {len(ENTRY)} is outside 1-500 characters")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8") as fh:
        read_back = fh.read()
    if read_back != ENTRY:
        raise SystemExit("Read-back verification failed: file content differs")

    print(f"Wrote {path}: {len(ENTRY)} chars, read-back verified exact match.")


if __name__ == "__main__":
    main()
