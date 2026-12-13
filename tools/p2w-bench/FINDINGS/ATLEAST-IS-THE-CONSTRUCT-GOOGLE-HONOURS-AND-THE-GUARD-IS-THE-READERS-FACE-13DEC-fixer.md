# `lineRule="atLeast"` is the line construct Google honours — and the guard has to be the READER's face

**13 Dec 2026, fixer run. Class `00_page_count` (STAGE A). Attempt 34. Outcome: reverted, patch saved.**

## The one line

Declaring the drawn pitch as `w:line` under `lineRule="atLeast"` (instead of the hairline
`w:before=pitch-0.069em + w:line=1.38*size` under `lineRule="exact"`) **clears 6 of the 16 Google
page-count refusals with no Google document worse** — and cannot land yet, because on this corpus it
makes 20 documents worse in LibreOffice. The guard that decides *when* the construct is safe is the
line height of the face the READER substitutes, and this run's guard used the wrong number.

## Why the hairline cannot work and this can

The engine writes a flow line as `w:before = pitch − 0.069·size`, `w:line = 1.38·size`,
`lineRule="exact"`. LibreOffice honours `exact`, so it lays `before + line/20` = the pitch the page
drew. Google does not implement `exact`: it lays its **own natural line height** for the face and
charges `before` on top, so every flow line is `1.11 em` too tall and a page that fits in
LibreOffice spills in Google.

`atLeast` is the one rule both readers expand to `max(natural, w:line)`. Measured in this repository
at `DocxWriter:8473` for LibreOffice (1.164 em) and, this run, for Google through Drive. So when the
pitch is at least the face's natural height, **both** renderers lay exactly the declared pitch, and
the declaration is the pitch rather than a hairline plus a gap.

## The measurement

Control: the engine **in the tree** (`a8562a56b`), `-Dp2w.lineRule=exact`, byte-identical to a
clean-tree build (`document.xml` md5 `036d7312…` both). Arm: the same engine with the construct on.
Both arms rendered through the same Drive path (`gpage.py`, unique name per upload).

| document | source | Google HEAD | Google atLeast | LibreOffice HEAD → arm |
|---|---:|---:|---:|---|
| 363_warranty_card | 1 | 2 | **1** | 1 → 1 |
| 59_landscape_mixed_portrait | 2 | 3 | **2** | 2 → 2 |
| bus-timetable-station-left-times-right | 1 | 2 | **1** | 1 → 1 |
| price-list-2col-dense-right-aligned | 1 | 2 | **1** | 1 → 1 |
| price-list-right-aligned-amounts | 1 | 2 | **1** | 1 → 1 |
| script-devanagari-heavy-08 | 1 | 2 | **1** | 1 → 1 |
| 041122-Account_Opening_Form | 9 | 14 | 14 | 10 → 10 |
| Account_Opening_Form_Fillable_filled | 9 | 14 | 14 | 10 → 10 |
| Prakashan_Print_Fidelity_Handbook | 10 | 19 | 19 | 10 → 10 |
| the other 10 | — | unchanged | unchanged | unchanged |

Google: 6 cleared, 13 unchanged, 0 worse. LibreOffice: 0 page-count movements on all 19.

## Why it cannot land

`rank.py` on the full corpus with this engine:

```
verdict 'REGRESSION: 20 document(s) worse than baseline'
  script-devanagari-heavy-08        1.69 -> 47.62
  script-kannada-05                 8.47 -> 50.81
  script-telugu-03                  3.67 -> 42.70
  script-bengali-02                 2.84 -> 40.34
  script-malayalam-06               5.29 -> 34.38
  71_invoice_space_aligned_no_rules 11.19 -> 37.76
  mutual-fund-statement             19.50 -> 32.61
```

Page counts do not move; the **lines** do. Where the substitute face is taller than the declared
pitch, `atLeast` expands to the face and every line below moves.

The guard this run wrote asked the *embedded* font: `(ascent − descent)/1000` from the PDF's font
descriptor, defaulting to 1.20 em. For Noto Serif Devanagari that descriptor reads about 1.1–1.2 em
while the reader lays **1.555 em**, so the guard let the construct through exactly where it costs
most. Two narrower arms were measured first and both refuted: `atleast` scoped to flow-only lines
(041122 12→14, Fillable 12→14, Prakashan 13→19, and 363 lost its win), and `atleast` scoped to
sources of 1–2 pages (this one: the Google numbers above, and the 20 LO regressions).

## What the next run should do

1. **Guard on the reader's face, not the embedded one.** The number needed is the line height
   LibreOffice/Google lay for the family written into `w:rFonts` (Liberation Serif 1.277, Liberation
   Sans 1.164, DejaVu 1.164, Noto Serif Devanagari 1.555). `probe-cellbox.py` and `calibrate.py`
   already measure this shape of quantity; a per-family table measured once is the fix.
2. **Keep the construct.** It is the only rule measured to make Google lay the drawn pitch. Six
   refusals is the largest single-arm movement on this class in the record.
3. The patch is `FINDINGS/patches/atleast-line-rule-13DEC-fixer.patch` (227 lines, applies to
   `a8562a56b`, mode `-Dp2w.lineRule=atleast|atleastflow`, default left at `exact` in the saved
   patch — flip `lineMode()`'s default to land it).

## A second defect found on the way, and fixed

The cached corpus in `/scratch/work/p2w/out` was **not** the tree's engine output, although
`/scratch/work/p2w/.stamp` claimed `a8562a56bb5e7cb3`. Measured: a clean-tree build of
`Prakashan_Print_Fidelity_Handbook` gives `document.xml` md5 `036d7312…` (1092636 bytes), the cache
held `a332e480…` (1013148 bytes) — fewer `<w:drawing>` runs. The build is deterministic (two runs,
same md5), so this was a stale cache, not a flaky one.

Consequence: every Google page count read from the store described documents the tree does not
produce. The three 9/10-page forms read **12 / 12 / 13** from the cache and **14 / 14 / 19** from the
tree's own engine. This run rebuilt the corpus on the tree's engine and re-scored all 243 documents;
`rank.py` now says `OK: no regressions against baseline` on `a8562a56b` and `regress.py --check`
PASSES. The store is true for the engine in the tree for the first time today.
