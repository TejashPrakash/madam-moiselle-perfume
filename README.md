# Madam Moiselle Perfume — DIY One-Liner

[![make.fun bounty](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/TejashPrakash/madam-moiselle-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/TejashPrakash/madam-moiselle-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

A program/v1 entry for the Madam Moiselle perfume bounty: `main.py` writes one
276-character DIY recipe line (all 14 public notes, grouped proportions, ethanol
maceration, patch-test/flammable warnings) to the contract output path.

## Run

```bash
python main.py
```

Writes `$MAKEFUN_OUTPUT_DIR/entry.txt` if that variable is set, otherwise
`/output/entry.txt` (local fallback `./output/entry.txt`). Output is UTF-8,
LF-terminated. `candidates.txt` lists 29 drafted lines; `evaluation.txt`
scores them against the RULES judge criteria and picks the winner.
