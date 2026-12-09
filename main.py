#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — one DIY recipe, 280 characters.

An original "inspired by" recreation from the public notes only: citrus top
(bergamot, orange, mandarin, orange blossom), floral heart (Turkish rose,
jasmine, ylang ylang, mimosa) and warm base (patchouli, vanilla, vetiver,
tonka, white musk, opoponax). A number after a name is that many drops;
"rest 1 drop" means every note listed without a number is one drop. The
commercial formula is proprietary and is not claimed here.

The closing line is a double callback: "patience" is both the two-week
maceration the recipe asks for and the final "note" of the perfume itself.
"""
import os

ENTRY = (
    "DIY Madam Moiselle: 30ml alcohol, bergamot 3, orange 2, mandarin 2, "
    "orange blossom; Turkish rose 3, jasmine 2, ylang ylang, mimosa; "
    "patchouli 2, vanilla 2, vetiver, tonka, white musk, opoponax, "
    "rest 1 drop. Macerate 2w dark, dilute first. Patch-test; avoid "
    "eyes, flame \u2014 patience."
)

# All 14 public notes must appear: 4 top, 4 heart, 6 base.
NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
)


def main() -> None:
    text = ENTRY.strip()
    encoded = text.encode("utf-8")
    assert encoded, "entry must not be empty"
    assert text == text.strip() and text, "entry must not be whitespace only"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    missing = [n for n in NOTES if n not in text]
    assert not missing, f"entry is missing public notes: {missing}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
