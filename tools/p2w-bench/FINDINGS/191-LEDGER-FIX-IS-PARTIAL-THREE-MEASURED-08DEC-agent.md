# The ledger fix does not fix the corpus: three documents measured in Google, two still refused

08 Dec 2026 · agent · measured with real Drive round-trips, not a model

## What was actually measured

Commit `1893242da` makes `fitPage` charge the reader's line height and triggers
`shaveToFit` from that honest ledger. It was verified on ONE document and the fix was
described as the answer. Three more refused documents were then run through the real
pipeline — docx → `GOOGLEDRIVE_UPLOAD_FILE` → `COPY_FILE_ADVANCED` with
`mimeType=application/vnd.google-apps.document` → `EXPORT_GOOGLE_WORKSPACE_FILE` as
`application/pdf` → page count with PyMuPDF.

| document | source | Google before fix | Google with fix |
|---|---|---|---|
| 19_hanging_indent_txtpos | 1 | 2 | **1** (fixed) |
| 315_gazette_notification | 1 | — | **1** (fixed) |
| 16_right_aligned_amounts_txtpos | 1 | 2 | **2** (still refused) |
| 17_three_column_widths_txtpos | 1 | 2 | **2** (still refused) |

**So the fix is real but partial. It cannot be described as fixing the 191.**

## Why the two still fail: the footer, and drift that the ledger still does not see

Both documents fail the same way. Page 2 carries ONLY the footer line — 79 and 88
characters — while page 1 stops far short of the paper.

**16_right_aligned_amounts_txtpos**
- page height 841.89, source last y 807.62
- Google page 1 last text y = **563.46** — 278 pt of the sheet left empty
- page 2 holds only "Sri Lakshmi Fabrics • Ledger 2025-26 Q1 • Amounts in Indian Rupees | Page 1"
- the footer paragraph carries `w:before="6405"` = **320.25 pt**, so it cannot fit in 278 pt
- accumulated drift, same text line, source y → Google y:
  - "Closing balance as on 30-06-2025..." 385.94 → 492.66 = **+106.72 pt**
  - "Prepared by: Accounts Section..." 438.84 → 563.46 = **+124.62 pt**
- the table sits above "Closing balance": 1 table, 13 rows, every row `w:trHeight val="380" hRule=exact`
  = 19.0 pt, 4940 twips = 247.0 pt declared. The 106 pt of drift accumulated inside it,
  i.e. Google lays those rows about **8 pt each taller than declared**.

**17_three_column_widths_txtpos**
- **no tables at all** — so the table explanation does not cover this one
- Google page 1 last text y = **647.80** — 194 pt left empty
- the footer paragraph carries `w:before="4314"` = **215.70 pt**, more than the 194 pt left
- page 2 holds only "KSRTC Yeshwanthpur depot • Trip sheet 18-08-2025 • Revenue in Indian Rupees | Page 1"

So in both cases the engine's ledger reached exactly `flowTw = budgetTw`, the shave fired
(`SHAVE over=96 left=0` on 16), and Google still overflowed. **The ledger is still short by
an amount the current correction does not model.** On 16 that residue is inside the table
rows; on 17 there are no rows, so it is somewhere else in the line/gap accounting.

## One hypothesis tested and REFUTED

Google's exported PDF reports 61 spans at 11.0 pt where the source has 27 at 9.0 pt, which
looks like font-size inflation and would explain the taller lines. It is not:

- `w:sz` in the .docx is correct: 9.0 pt x27, 8.5 x7, 8.0 x6 — matching the source
- 25 of 67 runs carry no `w:sz`, but every one of them is a whitespace or `<w:tab/>` run
- comparing the same strings side by side, the sizes are identical: 12.0, 8.0, 11.0, 8.5, 8.0
  in both
- the 11.0 pt spans in Google are zero-width spaces — the engine writes `<w:tab/>` as U+200B

Do not re-test this.

## What this means for the next attempt

The correction has to be right for **every** charge Google makes, not just the line box.
The three candidates, in order of measured size:

1. **Table rows** — 13 rows of 19 pt declared, ~8 pt over each on 16. This is the largest
   single residue measured so far.
2. **The remaining line/gap drift on a page with no tables** — 17 still overflows, and its
   only structure is text and gaps, so the line charge is still not the whole story.
3. **The footer's own `w:before`** — 320 pt and 216 pt in these two documents. It is the
   thing that actually breaks the page, because it is the largest single gap on the sheet.
   A page that is 100 pt over in total will always break exactly here.

A shave that only trims the page's gaps cannot rescue a page whose last gap is a third of
the paper. Either the ledger must be exact enough that the page is never over, or the
footer's gap must be the first thing given up rather than the last.
