# The table patch is real and measured in Google: 36.65 pt recovered, 5.2 pt still short

08 Dec 2026 · agent · real Drive round-trip

## The measurement

`16_right_aligned_amounts_txtpos`, 1 page in the source, 2 pages in Google. Three builds,
each uploaded through the same path (docx → `GOOGLEDRIVE_UPLOAD_FILE` →
`COPY_FILE_ADVANCED` as `application/vnd.google-apps.document` →
`EXPORT_GOOGLE_WORKSPACE_FILE` as `application/pdf`):

| build | Google pages | page 1 last text y | page 2 |
|---|---|---|---|
| HEAD | 2 | 563.46 | 79 chars, footer only |
| `docGrid type="lines" linePitch=276` | 2 | 563.46 | 79 chars, footer only |
| **table-row charge patch** | 2 | **526.81** | 79 chars, footer only |

The table patch recovers **36.65 pt**. The footer's `w:before` is 320.25 pt and the sheet
now has 841.89 − 526.81 = **315.08 pt** free. It misses by **5.17 pt**.

So the patch is directionally right and nearly sufficient, and the remaining 5.2 pt is the
line-ledger term that is still uncorrected in this build.

## What this settles

1. **The table row charge is real in Google.** The subagent's arithmetic said 13 rows ×
   8.21 pt = 106.7 pt of over-charge against my measured +106.72 pt of drift; the patch
   removed 36.65 pt of it on a build that only fixes the cell box, not the declaration.
   Direction and magnitude are confirmed by a renderer, not by a model.
2. **The line grid is dead.** One attribute changed and nothing else; the output is
   identical to the hundredth of a point. Google does not implement `docGrid`.
3. **No construct makes both renderers agree.** With the grid refuted, every OOXML
   construct that could express an absolute line advance has now been measured and none
   works. Where the source pitch is tighter than one of Google's line heights, the page
   count cannot be preserved in Google by any .docx the engine can write.

## What must not be repeated

The line-ledger shave (`1893242da`) was measured by the fixer and reverted (`5d4d14de0`).
The census is worse than the revert message says:

- corpus mean share5 **6.71 → 5.77 → 16.24**; worse than the 15-Nov baseline **63 → 136**;
  clean **127 → 82**
- **89 up, 3 down, 151 unchanged**; 83 of the 136 are this commit's doing
- **the page break moved on 0 of 244 documents** — every one of the 136 is a pixel shift
  inside pages that break in exactly the same place
- shave firings went **10 events on 6 documents → 197 on 159**
- `w:before` removed per page: ledger −1461 tw, shave −96 tw. The ledger accounts for 91.3 %
  of the spacing deleted, and the shave produces the 80–90 point collapses

And the commit message's claim that "not one scored document moved" is **false**.
`20_numbered_list_separate_column_txtpos` is scored, not refused, and moved **0.02 → 57.74**.
Its output is not byte-identical to HEAD; the tightened trigger changed one attribute of 39
paragraphs, `w:before 527 → 171`, which lifted one line 17.8 pt and cost 57.72 points.

That claim was mine and it was wrong. The lesson is the same one this repo keeps teaching:
a number that describes something other than what it is printed against.

## The next experiment, precisely

Take the table patch and add the line correction **only where the page is genuinely over**,
then measure the same document. The table patch has already brought the page to within
5.17 pt; the line term is worth 10.85 pt per line, so a correction that touches even one
line would clear it. The risk to LibreOffice is confined to the pages that are over, which
are exactly the pages that are refused today and score nothing.
