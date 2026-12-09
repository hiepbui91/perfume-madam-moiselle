#!/usr/bin/env python3
"""Madam Moiselle perfume, DIY edition.

Writes one short DIY recipe for making Madam Moiselle perfume at home
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The recipe is an original "inspired by" recreation from the public notes:
top orange, mandarin, bergamot, orange blossom; heart Turkish rose,
jasmine, ylang-ylang, mimosa; base patchouli, white musk, vanilla,
vetiver, tonka, opoponax. Numbers are drops into 30 ml alcohol.

Deterministic: the same fixed text, byte for byte, on every run.
No input is read, no network is used, nothing else is written.
"""

import os

ENTRY = (
    "Madam Moiselle EDT: 30ml alcohol; bergamot 8, orange 6, mandarin 4, "
    "orange blossom 3, Turkish rose 4, jasmine 3, ylang-ylang 2, mimosa 2, "
    "patchouli 3, vetiver 2, vanilla 2, tonka 1, opoponax 1, white musk 2. "
    "Macerate 14 days, shake daily, filter. Patch-test; avoid eyes/sun."
)


NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang-ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    if not 1 <= len(text) <= 280:
        raise SystemExit("entry must be 1-280 characters, got %d" % len(text))
    missing = [n for n in NOTES if n not in text]
    if missing:
        raise SystemExit("entry is missing public notes: %s" % ", ".join(missing))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise SystemExit("entry.txt did not round-trip byte-identical")
    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
