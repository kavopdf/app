# 27 DEC — `defect-group-big:font` attempt 5/10: the epsilon snap in `halfPointsDown`
# clears `10_font_sizes` on Prakashan and WORSENS its share@5px — REVERTED

**Run:** fixer, 27 Dec 14:xx IST slot · **Row:** `defect-group-big:font` (4/10 -> 5/10) ·
**Outcome: REVERTED** · `regress.py --check` refused it · txt gate PASS.

## What was wrong (measured, sub-agent `font size epsilon census`)

`DocxWriter.halfPointsDown` floors `sizePt * 2` to an int. The page sets its heading with
`/VTXKUP 21.333008 Tf` under a `0.75 0 0 0.75 0 0 cm`, so the size the engine holds is
**15.999756 pt** while the page drew **16.0**. `PdfToWord.java:2337-2344` takes the Tf operand and
multiplies by the CTM scale (15.999756 = 21.333008 * 0.75); nothing rounds it back.

    floor(2 * 15.999756) = floor(31.999512) = 31 -> w:sz 31 = 15.5 pt

Prakashan_Print_Fidelity_Handbook's `.docx` carried w:sz 31 (x4), 37 (x9), 57 (x3) where the source
draws 16.0 (4 runs), 19.0 (9), 29.0 (2) — and 33.0 correctly as w:sz 66. The source's size set has
15 members, `10_font_sizes` needs `common >= int(15*0.8) = 12`, and common was 10, missing
{9.0, 9.5, 16.0, 19.0, 29.0}.

## The change

`DocxWriter.java`, one expression in `halfPointsDown`:

    BEFORE  return Math.max(2, (int) Math.floor(sizePt * 2f));
    AFTER   return Math.max(2, (int) Math.floor(sizePt * 2f + 1e-3f));

The epsilon absorbs float error only (0.0005 pt): the nearest genuinely off-grid size in the corpus
is 0.0020 pt away and the floor still rounds 5.8 -> 5.5. Blast radius measured by the sub-agent over
all 244 PDFs and confirmed by the build: **1 of 244** `word/document.xml` moved — Prakashan, and it
moved exactly 6 sizes (6.999756->7.0, 9.999756->10.0, 10.999512->11.0, 15.999756->16.0,
18.999756->19.0, 28.999512->29.0).

## Measured, Google (primary)

Release `p2w-fontsnap-27dec`, suffix `fontsnap27`, engine `60889c00b1e49852`, 1 of 1 measured:

| | before | after |
|---|---:|---:|
| Google checks, Prakashan | 29 / 47 | **30 / 47** |
| `10_font_sizes` | FAIL | **PASS** |
| `10_font_sizes` failures of 244 | 9 | 8 |

0 documents lost a check. LibreOffice: 31 / 47 (unchanged count, no check lost). Google clean 28 of
244, LO clean 75 of 244, refused 0 / 0 — unchanged, Prakashan is 17 checks from clean.

## Why it did NOT land — the pixel table

`regress.py --check`, full corpus, 243 of 243 scored on the new engine:

    docx: 1 REGRESSION(S)
      Prakashan_Print_Fidelity_Handbook   68.16 -> 68.73   share@5 up 68.16 -> 68.73 vs the last commit

Making the glyphs the size the page drew makes them slightly wider at the same origin, and
`share@5px` — the fraction of source ink with no counterpart within 5 px — rises by 0.57 pt on a
document already at 68. The gate has no override for a per-commit worsening and NO DOCUMENT GETS
WORSE is a non-negotiable, so the change is reverted. A check gained is not worth a document getting
worse.

## What the attempt also found — the table was a measurement behind

The measurement on the patched engine moved four OTHER rows, none of them this change's:

    40_devanagari_shaping_font   55.64 -> 55.69  DEEPENED   (attempt 4's engine dc5072e4a11656a6)
    76_devanagari_table          12.25 -> 12.24  better
    script-devanagari-heavy-08   25.76 -> 25.71  better
    script-gujarati-04            4.53 ->  4.27  better

Those are the per-span table-cell `w:sz` change (commit e62d3309d, 27 Dec) whose `.docx` bytes
moved 5 documents and which was landed **without the pixel table being re-measured** — the last
RANKING.csv commit (46c5b58b7) names engine a2bf1e37da63c69e. So the tree has carried an unmeasured
engine change since 08:49. This run re-measured the table 243/243 on dc5072e4a11656a6 after the
revert; `40_devanagari_shaping_font 55.64 -> 55.69` is named in DEBT-JUSTIFIED.json with the reason
(it came with Google 43/47 -> 45/47 and LO 42/47 -> 45/47) and the level is frozen at 55.69.

## State after the revert

* Engine back at `dc5072e4a11656a6` (docx fingerprint `70498af513ff34e2`), corpus reconverted
  244/244, `word/document.xml` byte-identical to HEAD's manifest on 244 of 244.
* The Google and LibreOffice store records for Prakashan restored to the HEAD records (they are the
  true measurements of these bytes, engine dc5072e4a11656a6 / docxml 8180b764).
* `regress.py --check` PASS, txt gate PASS (2 improved, 0 worse).
* `defect-group-big:font` is still open: 5 of 10 attempts.

## The next arm this leaves

`10_font_sizes` still fails on 8 documents. On Prakashan the remaining missing sizes are 9.0 and 9.5,
which are renderer-side (the .docx does write w:sz 18 and 19 for them). The engine-side 16/19/29
sizes are reachable only at the cost of 0.57 of share@5px — so a future attempt on this row should
not re-try the epsilon snap, and should say so.
