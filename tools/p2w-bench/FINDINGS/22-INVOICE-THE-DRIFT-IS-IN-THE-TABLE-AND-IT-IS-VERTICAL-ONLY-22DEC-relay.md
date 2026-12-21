# 22_invoice: the drift is in the table, and it is vertical only

**Run:** relay, 22 Dec 2026. **Row:** `regression:22_invoice_four_columns_txtpos`, attempt 2 of 5.
**Outcome:** reverted — the diagnosis is real and reproducible, the fix is not yet found.

## The row

    share5 0.00 -> 0.32 (+0.32); Google on this engine 41/42, failing 18_displacement

41 of 42 checks pass. One check fails, on a one-page document. This is the closest document in the
pending queue to clean.

## First: is the record stale? No.

`benchmarks/gverify/22_invoice_four_columns_txtpos.json` carries engine `a252139c6eb989ca`
(2026-12-20), not the engine in the tree. Re-rendered through Google Docs on `bd92cc904b0c3beb`
(stage → `GOOGLEDRIVE_CREATE_FILE` → export PDF → `verify_google.py`):

| | stored record | fresh render on the tree |
|---|---|---|
| passed | 41 / 42 | **41 / 42** |
| `18_displacement` | fails | **fails** |
| `med_dy` | 15.4 | **15.4** |
| `worst_dy` | 42.5 | **42.5** |
| `n_out` of 71 runs | 63 | **63** |

Identical. The engine stamp differs because the document's bytes are the same bytes this build
emits — the record is current in substance. **The defect is real.**

## Where the drift is

`med_dx` is **−0.4 pt**. Nothing is horizontally displaced. This is vertical only, and the check's
budget is 4 runs of 71 against 63 out.

Aligning every word of the source against the same word in the render, in page order:

| source Y | dy | first word at that line |
|---|---|---|
| 49.14 | −0.06 | `DECCAN` (letterhead) |
| 162.31 | **4.39** | `Description` — table header row |
| 183.98 | **12.33** | `A4` — first item row |
| 278.98 | 15.48 | `Box` |
| 354.98 | 18.87 | `Cartridge` |
| 421.54 | 26.92 | `Taxable` |
| 498.43 | 22.84 | `Amount in words` |
| 560.43 | 17.21 | `Authorised` |
| 798.76 | **−2.29** | footer |

Two facts fall out of that table:

1. **The drift is entirely inside the table.** It is ~0 above it and back to ~0 at the page footer.
   The footer is a separately positioned band, which is why it does not inherit the table's error.
2. **The largest single step is the table header row**, +7.94 pt between `Description` (4.39) and the
   first item row (12.33). After that it grows only ~0.65 pt per row. It is not a uniform
   accumulation — it is one tall row plus a small per-row excess.

## The same docx in LibreOffice

`measure1.py` on the tree: **share5 0.32, share10 0.00, median 1.44, max 3.36, recall 100.00.**
LibreOffice places this document within 3.36 pt everywhere. Google does not.

So the document is right, and **Google lays the table's rows taller than the rows declare**. That is
a renderer-specific construct, and it is the class of defect `GOOGLE_CELL_SLACK_TW` (40 tw) and
`GOOGLE_LINE_EM` (1.18 em) already exist to describe.

## The probe: what carries the 15.4 pt

The rows are declared `w:trHeight w:val="380" w:hRule="atLeast"` with each cell paragraph
`w:before="190" w:line="190" w:lineRule="exact"` — 9.5 + 9.5 = 19 pt = 380 tw, exactly the row.

Post-processed the docx (no Java build) and rendered each arm through Google:

| arm | `med_dy` | `worst_dy` | `n_out` |
|---|---|---|---|
| HEAD | **+15.4** | 42.5 | 63 |
| −45 tw (2.25 pt) `w:before` on **every** spacing element | **−7.2** | 20.3 | 66 |
| −45 tw on the 56 in-row spacing elements only | **+8.3** | 28.4 | 63 |

Two conclusions, both measured:

* **The in-cell `w:before` gap is 1:1 in Google.** 45 tw off each element moved the median by very
  nearly 45 tw times the number of elements above the median run. There is no damping to model.
* **The before-gap carries about 7.1 pt of the 15.4 pt.** Shaving it inside the rows takes the
  median from 15.4 to 8.3 and does not move `n_out` at all. The other ~8 pt is the row height
  itself, which the before-gap cannot reach: the gap is already down to `w:before="145"` and the
  remaining error is the row laying taller than its 380 tw declaration.
* Shaving everywhere, including the non-table paragraphs, **overshoots to −7.2** — the paragraphs
  above the table are correctly placed and must not be touched. Any arm here must be scoped to
  `w:tr`.

## Why it did not land

The before-gap lever alone cannot clear `18_displacement`: it recovers 7.1 of 15.4 pt and leaves the
median at 8.3. Landing a change that does not clear the check would still cost a full-corpus Google
and LibreOffice regression, and this document is 41/42 — one arm away from clean. It is worth the
row-height arm first, not a partial before-gap arm.

## Next lead, for the next run

**The table header row is ~8 pt too tall on its own, and it is the largest single step in the
drift.** A header row is written by a different path from the item rows (`table-with-no-header-row`
is a named rung in `DocxWriter.java`). Measure the header row's declared `w:trHeight` and its laid
height in Google first; if the header is the whole 8 pt, the item rows need only ~0.65 pt each and
the document is one arm from 42/42.

## Method note

The Google loop costs one `upload` + one `GOOGLEDRIVE_CREATE_FILE` + one export per arm, about 40 s,
and it can be driven on a **post-processed docx with no Java build at all**. That makes dose-response
on the primary renderer cheap, and it is how both arms above were measured. Use it before writing
engine code.

---

# Addendum — attempt 3: the decomposition, and why the before-gap cannot reach it

Measured on the HEAD render, one representative word per source line, source rows 19.00 pt apart:

| source Y | dy | step |
|---|---|---|
| 162.31 `Description` (header line, **above** the table) | **4.39** | — |
| 183.98 `A4` (first item row) | **12.33** | **+7.95** across a 21.67 pt gap |
| 202.98 `Legal` | 13.18 | +0.85 |
| 221.98 `Spiral` | 14.03 | +0.85 |
| 240.98 `Ball` | 14.88 | +0.85 |
| 278.98 `Box` | 15.48 | +0.85 |
| 354.98 `Cartridge` | 18.87 | +0.85 |
| 392.98 `Certificate` | 20.22 | +0.85 |

So the 15.4 pt median is three separate things, not one:

1. **+0.85 pt on every one of the 12 item rows.** The source lays them exactly 19.00 pt apart; the
   render lays each one 0.85 pt taller.
2. **+7.95 pt at the table top**, across a 21.67 pt gap between the header line and the first row.
3. **+4.39 pt of creep above the table**, accumulated over the paragraphs from the letterhead down.

**The tolerance is 3.3 pt.** `_tol(size) = min(max(0.35 * size, 1.5), 4.5)` at `verify_google.py:6366`
is 3.325 pt at the 9.5 pt size these runs carry. So all three terms have to go, not just the big one.

## The probe that settles it

Shaved 176 tw off the first row of each table and 17 tw (the 0.85 pt dose) off every other row:

| arm | `med_dy` | `worst_dy` | `n_out` |
|---|---|---|---|
| HEAD | +15.4 | 42.5 | 63 |
| two-part row shave | **+10.9** | 32.0 | 62 |

It barely moved, and **that is the finding**: `w:trHeight` is `380` with `hRule="atLeast"`, and the
content (`w:before` 190 + `w:line` 190 `exact`) is already **at** 380. Taking 17 tw out of the
before-gap leaves 363 tw of content, the `atLeast` floor holds the row at 380, and Google lays
380 + ~17 tw anyway. **The per-row excess is outside the before-gap lever's reach.**

## The arm the next run should build

Lower `w:trHeight` by the measured 0.85 pt per row **and** take the content down with it, so the
`atLeast` floor sits where the render actually lands. Then the 7.95 pt table-top step, then the
4.39 pt creep above the table. Three levers, all needed, because the tolerance is 3.3 pt — and the
first of them cannot be reached by the gap at all.

---

# Addendum 2 — attempt 4: the three-lever arm, and how far it gets

Five arms, each one Google render, all on a post-processed docx with no Java build:

| arm | `med_dy` | `worst_dy` | `n_out` (budget 4) | verdict |
|---|---|---|---|---|
| HEAD | +15.4 | 42.5 | 63 | 41/42 |
| −45 tw `w:before`, in-row only (attempt 2) | +8.3 | 28.4 | 63 | 41/42 |
| −176 tw first row, −17 tw the rest (attempt 3) | +10.9 | 32.0 | 62 | 41/42 |
| −17 tw `w:line` everywhere, nothing else | +7.6 | 32.7 | 59 | 41/42 |
| −17 tw `w:line` **and** −17 tw `w:trHeight`, before untouched | +7.0 | 30.5 | 59 | 41/42 |
| **−17 tw `w:line` + −17 tw `w:before` + −17 tw `w:trHeight`, in-table** | **+2.6** | **7.8** | **22** | 41/42 |

**The three together are the arm.** Dropping the before-gap is worse (7.0 against 2.6), so it is
load-bearing; taking only the before-gap is worse still (10.9). The `0.85 pt` excess appears twice —
once per line and once per row — and they are the same renderer excess seen from two directions.

## The residual, which is what the next run needs

Two scoping questions, no new mechanism:

* **Table 1 (the totals table) under-corrects.** Its rows sit at **+6.27** and **+3.79**. Its
  `w:before` is already 144 and 109 tw, not 190 — a flat −17 tw is the wrong dose for a row whose
  content was never at its declaration to begin with.
* **The footer band overshoots to −7.78.** `Authorised Signatory` took the global `w:line` reduction
  and did not need it. The footer is a separately positioned band; it must be out of scope.

## The arm to build

Per row, rather than a flat shave: `line' = line − 17`, `trHeight' = trHeight − 17`,
`before' = trHeight' − line'`. That normalises every row to *content equals declaration* instead of
subtracting a constant, and it is a formula rather than a per-document fit — which matters, because
hand-tuning one document's gaps is exactly what the corpus rules forbid. Then scope the `w:line`
reduction to the body and the tables, not the footer band.

`n_out` 22 → under 4 is the gap to close, and both remaining terms are scoping.
