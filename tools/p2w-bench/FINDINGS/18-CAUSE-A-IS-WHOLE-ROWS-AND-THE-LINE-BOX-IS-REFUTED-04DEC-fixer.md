# 18_displacement, cause A: the out-runs are whole table ROWS, and the line box is refuted

**04 Dec 2026, fixer slot 13:19 IST. Engine `ffc0602ac3221d26`. Every number here is Google's.**

## Why this was worth a slot

24 documents fail `18_displacement` and nothing else; 12 of them are what the 04 Dec census calls
**cause A** — a handful of runs 1.02–1.7× tolerance, not a block moved off the page. A cause A document
that loses its last 1–2 out-runs becomes CLEAN outright, so one lever here is worth up to 12 documents,
which is more than any other check on the board except `44_header_footer`.

## What the failing runs actually are

`verify_google.py:6242` already records `out_runs` with the run's own text. Read for the first time in
this slot, on two cause A documents, they are not scattered lines — **they are one table row, every cell
at one identical `dy`.**

| document | runs matched | out | budget | worst pt | worst/tol | the out-runs |
|---|---:|---:|---:|---:|---:|---|
| `marksheet-university-consolidated` | 164 | 16 | 9 | 2.56 | **1.02** | 8 header cells of "Semester / Subjects appeared / Credits / …" all at −2.56, then "College / Sinhgad Institute… / Date of declaration / 24 June 2026" all at −2.54 |
| `two-tables-stacked-with-no-gap` | 72 | 5 | 4 | 2.95 | **1.14** | "Carton / Contents / Qty / Net weight (kg) / Gross weight (kg)", all at −2.95 |

Both were re-measured in Google twice this slot and both reproduced the store exactly (46/47, same
`n_out`, same `worst_pt`). So the store rows for these two are current, and the shape is not a
measurement artefact.

`marksheet` is the cheapest document in the corpus: it is 0.01 pt over its own tolerance on one row.
`two-tables` is one run over budget.

## The declaration, read out of the built .docx

Every cell paragraph in `marksheet`'s tables is emitted identically in shape:

    <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
               w:before="202" w:after="0" w:line="10" w:lineRule="exact"/>
    <w:trHeight w:val="350" w:hRule="atLeast"/>

`w:line="10"` is 0.5 pt for 7 pt text, so the baseline inside a cell is set almost entirely by
`w:before` (194–210 tw, a dither), and every cell of a row shares one `before` — which is why a whole
row moves together and why the residual is a row property, not a run property.

Two facts that matter for whoever takes this next:

- Row 6 ("IV / 9 / 26") carries `before="202"` and `trHeight="350"` — **the same declaration as the
  failing row 1** — and is *not* out. The declaration does not predict the residual; the document has
  to be measured.
- The failing rows are the ones whose `before` is at the top of the dither (202 and 210), but row 7
  also has 210 and passes. So "raise the dither" is not a lever either; it is the same dither the
  02 Dec arms already found to be a local minimum.

## The refutation: the exact line box is load-bearing

The one construct the XML pointed at is `p2w.lineRule=auto` (auto cell boxes, `DocxWriter.java:172`),
which replaces `w:line="10" exact` with `w:line="240" auto` and pays the difference back into
`w:before` (`spacing()`, `DocxWriter.java:175-200`). Prediction written down before the arms ran: if the
0.5 pt exact box is the cause, both documents clear `18_displacement`; if it is not, both get worse.

| document | arm | n_out | budget | worst pt | med dy | verdict |
|---|---:|---:|---:|---:|---:|---|
| `marksheet-university-consolidated` | exact (control) | 16 | 9 | 2.56 | −0.6 | 46/47 |
| | `lineRule=auto` | **112** | 9 | 4.8 | −3.0 | 46/47, **7× worse** |
| `two-tables-stacked-with-no-gap` | exact (control) | 5 | 4 | 2.95 | −1.2 | 46/47 |
| | `lineRule=auto` | **12** | 4 | 4.8 | −2.0 | 46/47, **2.4× worse** |

Refuted on both, in the same direction, at 7× and 2.4×. The header row's displacement *grows* by 2.24 pt
when the box grows by 7.55 pt, i.e. the render honours about 30 % of the extra box — which is the
opposite of the "Google clamps the exact box" story. **The exact cell box is not the defect and must not
be relaxed.**

## What this leaves

The residual is a per-row `w:before` that is 2.5–3.0 pt (50–60 tw) short, on rows the writer cannot
identify from the declaration alone. Two consequences, both cheap for the next run:

1. A lever must add to a **row's** `before`, in the 40–60 tw band, and be judged per row — not to the
   line box, and not to `w:trHeight`, both of which are now measured.
2. The discriminating input has to come from the page: the row's own rect top against the baseline it
   drew. `cellBaseY` and `rowTopPagePt` are already threaded into the cell placement at
   `DocxWriter.java:7103-7113` for the multi-paragraph path and compute exactly this quantity
   (`wantPt = cellBaseY - rowTopPagePt`). The single-paragraph path above it does not use them.

That is the lead: **apply the existing `cellBaseY - rowTopPagePt` measurement to the single-paragraph
cell path**, bounded as the multi-paragraph path bounds it (`wantPt >= LINE_BASE * size`), and measure
`marksheet` (needs +2.56 pt on 2 rows, 0.01 pt from clean) and `two-tables` (needs +2.95 pt on 1 row,
1 run from clean) first. Falsifier: `340_bill_of_lading` (cause B, `med_dy −4.2`, 33/50 out at a flat
−5.55) must not get worse, and `checkbox-mixed-07` (0/37 out) must stay at 0.
