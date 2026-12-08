# The auto line box is a per-face constant, and the docx table understates the damage it did

**08 Dec 2026, fixer slot 16:21. Engine at HEAD `23ec6f778`. Every number below measured in this run
with `tools/p2w-bench/measure1.py` on the LibreOffice leg (`share5`).**

---

## 1. Four documents measure worse at HEAD than the table says they are

`benchmarks/RANKING.csv` is stamped for the engine in the tree (`ENGINE-STAMP.json` docx
`8f71d2d3e9039904`; `regress.py --check` prints *"the table matches this engine"*). Re-measuring the
same documents on that same tree gives a different, worse number:

| document | RANKING.csv share5 | measured at HEAD | delta |
|---|---:|---:|---:|
| `33_sans_nondefault_body` | 10.73 | **34.86** | +24.13 |
| `35_four_typefaces_one_page` | 9.10 | **27.15** | +18.05 |
| `41_coloured_headings_white_bg` | 14.14 | **19.72** | +5.58 |
| `365_recipe_card` | 13.84 | **14.75** | +0.91 |

These are not a new engine change: the tree was clean at HEAD when they were measured. The table and
the tree disagree, which means the gate's third leg is comparing a table with itself for these four.

All four carry the auto line box that landed at `6fc88ecea`, whose commit message reads *"share5 moved
on the LO leg: 0 of 243 - not one document, up or down"*. Four documents contradict it, and the worst
is +24.13.

## 2. Why: the box is written as a constant multiple of the em, and the reader lays the face

`spacing()` writes `w:line="240" w:lineRule="auto"` with `before' = before + line - AUTO_LINE_EM*size`,
`AUTO_LINE_EM = 1.15`. Every reader lays that box at **the substituted face's own line height**
`r*size`, not at 1.15 em. The pitch the reader gets is therefore

    pitch_reader = pitch_written - (AUTO_LINE_EM - r) * size

so the error is `(1.15 - r)` per line, **one sign, every line, accumulating down the page**. That is
the same structural failure the file's own doc comment describes for the hairline construct - it was
fixed there by putting the box inside Google's floor, and the auto construct reintroduced it with the
face ratio left as a constant.

`r` is not one number. Sweeping `-Dp2w.autoEm` on five of these documents (same tree, same build):

| document | autoEm 1.15 (HEAD) | autoEm 0.95 |
|---|---:|---:|
| `33_sans_nondefault_body` | 34.86 | **10.73** |
| `35_four_typefaces_one_page` | 27.15 | **9.10** |
| `41_coloured_headings_white_bg` | 19.72 | 77.82 |
| `365_recipe_card` | 14.75 | 28.03 |
| `19_hanging_indent_txtpos` | 0.00 | 0.00 |

`33_sans` also gives 10.73 at `autoEm` 0.85 (the remainder floors at zero, so 0.95 and 0.85 are the
same output) and 46.07 at 1.05 - the sign of the error is confirmed in both directions on one document.

**0.95 is right for two of these documents and catastrophic for two others.** A single global constant
cannot be the fix, which is what the file's own comment says and what this sweep measures: `r` differs
per substituted face, and the writer has no face metrics to ask (the engine carries `LINE_FACTOR` and
`ASCENT` as constants, no per-font ascent/descent/lineGap).

## 3. What was tried and refused this run

**Attempt A - `AUTO_LINE_EM` 1.15 -> 1.36, plus a bail that reverts a page to its exact construct when
the auto remainder floors.** Built, measured, **refused**: `33_sans` went 34.86 -> 43.36 (the raised
constant tightens the written pitch, so the reader drifts further, not less). The bail never fired on
this document because the remainder never floored at 1.36 em. Reverted in full.

**Attempt B - `AUTO_LINE_EM` 1.15 -> 0.95.** Built, measured on five documents, **refused**: it restores
`33_sans` to 10.73 and `35_four_typefaces` to 9.10, and wrecks `41_coloured_headings_white_bg`
(19.72 -> 77.82) and `365_recipe_card` (14.75 -> 28.03). Net negative, not pushed.

Neither attempt is on a branch: a constant that is measurably wrong for half the documents it touches
is not worth the minute a branch costs.

## 4. What the next run should do instead

The construct cannot be made right by a constant. Two paths that do not need face metrics:

1. **Take the face out of the construct.** Write the whole pitch into `w:before` and the box as
   `w:line="1" w:lineRule="auto"`. Word/LO lay `before + 1/240 * r*size` (a hairline, ~0), Google lays
   `before + max(1/240 * r * size, 0.069 * size)` - the floor binds, so Google's charge is `0.069 * size`
   for every face. The residue is `0.069 * size` a line *tighter* under LO, one sign, bounded, and it
   does not depend on `r`. That is the hairline argument applied to the auto rule.
2. **Bail on the measured drift, not on a predicted one.** The engine already writes the page twice;
   it can convert both and keep the one whose `share5` is lower. That is expensive per page and only
   worth it on a page that is refused today.

Either way the first step is the same and it is not a code change: **re-measure the 121 documents that
carry the construct and republish `RANKING.csv`**, so the table stops understating the debt by 24
share-points on the worst document. Until then the gate certifies a table that four measured documents
disagree with.
