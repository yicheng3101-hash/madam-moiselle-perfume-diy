#!/usr/bin/env python3
"""Madam Moiselle perfume DIY recipe entry for make.fun.

Writes one short DIY recipe (an original 'inspired by' recreation from
the public notes) to /output/entry.txt. Standard library only,
deterministic, no network, no input files.
"""

import os

# The entry: 277 characters, within the 1-280 gate.
# All 14 public notes, in the classic perfumery pyramid, as drop ratios
# into 10 ml of perfumer's alcohol (26 drops total, about 13% - EDP
# strength): top 3:2:2:2, heart 3:2:2:1, base 2:2:2:1:1:1. Macerate
# 4 weeks in the dark, then patch-test; bergamot oil is phototoxic,
# so keep treated skin out of the sun.
ENTRY = (
    "Madam Moiselle: 10ml perfumer's alcohol. "
    "Top 3:2:2:2 orange, mandarin, bergamot, orange blossom. "
    "Heart 3:2:2:1 Turkish rose, jasmine, ylang-ylang, mimosa. "
    "Base 2:2:2:1:1:1 patchouli, vanilla, white musk, vetiver, "
    "tonka, opoponax. "
    "Macerate 4wks. Patch-test; bergamot phototoxic."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
