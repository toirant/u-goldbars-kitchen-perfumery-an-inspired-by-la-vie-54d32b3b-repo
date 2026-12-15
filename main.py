#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.

Writes one short, beginner-mixable recipe (public notes only) to
$OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = """Kitchen Perfumery: Inspired-by La Vie Est Belle
Original, public notes only—not the proprietary formula. Makes 30.00g, ~15% eau de parfum: bright fruit, powdery flowers, sweet praline base. Use note-named fragrance oils/accords.
Top: blackcurrant 0.45g, pear 0.55g
Heart: iris 0.60g, jasmine 0.70g, orange blossom 0.55g
Base: praline 0.70g, vanilla 0.50g, patchouli 0.20g, tonka bean 0.25g
Perfumer's alcohol (or 190-proof ethanol): 25.50g
Total: 30.00g = 4.50g scent + 25.50g alcohol
Mix: tare a glass spray bottle on a 0.01g scale; add base, heart, then top and swirl 30s. Add alcohol, cap, shake 1 min, label/date. Macerate cool/dark 14 days, shaking daily week 1, then rest 2 days; test on paper.
Patch test: dab inside your elbow, wait 24 hours; do not use if it itches, burns or reddens.
"""


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
