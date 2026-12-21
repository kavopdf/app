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
