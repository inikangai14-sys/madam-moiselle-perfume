# How to Make Madam Moiselle Perfume

[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/inikangai14-sys/madam-moiselle-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/inikangai14-sys/madam-moiselle-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

Entry for the make.fun bounty
[u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
($2 USDC, fee $0).

## The entry

`main.py` (Python stdlib only) writes one DIY recipe — an original
"inspired by" recreation from the public notes — to `/output/entry.txt`
(280 characters):

> DIY Madam Moiselle: 30ml alcohol, bergamot 3, orange 2, mandarin 2, orange blossom; Turkish rose 3, jasmine 2, ylang ylang, mimosa; patchouli 2, vanilla 2, vetiver, tonka, white musk, opoponax, rest 1 drop. Macerate 2w dark, dilute first. Patch-test; avoid eyes, flame — patience.

A number after a note name is that many drops; "rest 1 drop" means every
note listed without a number is one drop. The recipe covers all 14 public
notes (4 top, 4 heart, 6 base) grouped by accord, concrete proportions, a
2-week dark maceration, "dilute first", and a patch-test + eyes/flame
safety note. The commercial formula is proprietary and is not claimed here.
The closing line is a double callback: "patience" is both the maceration
the recipe asks for and the final "note" itself.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Self-checks

The program asserts before writing: UTF-8, non-whitespace, single line,
1–280 characters. Output is byte-identical across runs (verified by
re-running and comparing sha256).

## License

MIT — see `LICENSE`.
