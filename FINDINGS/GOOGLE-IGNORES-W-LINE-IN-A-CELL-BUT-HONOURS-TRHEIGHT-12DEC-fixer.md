# Google ignores `w:line` inside a table cell and honours `w:trHeight hRule="exact"`. The row lever is `trHeight`.

**12 Dec 2026, fixer run. Two probes, ten rows, one upload each, measured off the exported PDF.**

`FINDINGS/WHY-GOOGLE-BREAKS-EARLY-341-330-401-12DEC-geneA-01-fixer.md` narrowed three refusals to one question:
the engine declares a cell line box of 0.45 pt (`w:line="9" w:lineRule="exact"`) and Google lays the row
at 16.28 pt instead of 13.0 pt — ≈8 pt a row, which is what runs `341`'s table off the sheet, hides six
of `330`'s rows, and leaves `401` with an empty second sheet. This is that number, measured directly.

## Probe 1 — `w:line` in a cell paragraph, nine values, one table

One table, nine rows, one cell each, `Ag` + the value at 10 pt, and each cell paragraph's spacing set to
`w:line = N w:lineRule="exact"` for N in 0, 9, 40, 80, 120, 160, 200, 240, 300 twips. Uploaded,
converted to a Doc, exported, baselines read with PyMuPDF:

| `w:line` (twips) | 0 | 9 | 40 | 80 | 120 | 160 | 200 | 240 | 300 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| **row pitch in Google (pt)** | 12.50 | 12.50 | 12.50 | 12.40 | 12.50 | 12.50 | 12.50 | 12.40 | 12.50 |

**Flat. Google ignores `w:line` and `w:lineRule` in a table cell entirely** — a range of 0 to 300 twips,
i.e. 0 to 15 pt of declared line box, moves the row by nothing. Google lays the cell at its own line
height, ≈1.25 em for the face it substitutes at 10 pt. There is no cell construct in `w:line` to tune,
which is why the flow construct (`auto`) moved none of these three documents and why `autoflow`
(flow only, cells exact) moved them no further.

## Probe 2 — `w:trHeight hRule="exact"`, five values, one table

Same table, same text, no `w:line`; each row carries `w:trHeight w:val=N w:hRule="exact"` for N in 240,
400, 600, 800, 1200 twips:

| `w:trHeight` (twips) | 240 | 400 | 600 | 800 | 1200 |
|---|--:|--:|--:|--:|--:|
| asked (pt) | 12.0 | 20.0 | 30.0 | 40.0 | 60.0 |
| **row pitch in Google (pt)** | 12.80 | 21.00 | 30.70 | 40.50 | 61.90 |

**Honoured, to within 0.8–1.9 pt, and monotone.** The first row is the content-driven floor (a 10 pt
line needs ~12.5 pt, and 12.0 asked is below it); every row above the floor tracks the value asked to
within about 1 pt, including +1.9 pt at 60 pt.

## What this means for the three refusals

The row height is the lever, the lever is `w:trHeight hRule="exact"`, and the engine does not write it
on these rows — it writes a cell line box Google ignores. So:

    declared row pitch = cell w:line + w:before     <- Google ignores the w:line part
    rendered row pitch = max(Google's own line box, w:trHeight if present)

`341` declares 13.0 pt and gets 16.28 pt: the declared pitch is *below* Google's own line box for that
cell's type, so the row grows to Google's floor, 25 rows at once. Writing `w:trHeight` at the pitch the
page drew would pin the row where the source has it, and Google honours it.

**This is a construct, not a per-document rule**: every table row the engine writes has a pitch it
believes it drew, and the honest statement of that pitch is `w:trHeight hRule="exact"` on the row.

## What must be measured before it can land

1. **LibreOffice's side of the same probe.** Google is primary, but a `trHeight` that is exact in Google
   and clipping in LibreOffice trades one renderer for the other. Run the same five values through
   LibreOffice and compare; a row whose exact height is *less* than its content will clip there.
2. **A full-corpus build with `trHeight` on every row, and `regress.py --check` on all 244.** Rows that
   currently rely on growing to fit their content would be pinned, and that is exactly the kind of
   change that makes a document worse in a way one document cannot show.
3. Only then, the Google re-measure. The three refusals above are the ones that should move; `341` and
   `330` are the two that a correct row pitch should clear outright.

Nothing is landed here: this run measured the lever, it did not build it, and a writer change of this
size is not a thing to commit on one probe.

## Reproduction

Both probes are one upload each. The document is built with `python-docx` (a one-column table, `Table
Grid`, `Ag`+value at 10 pt), then `word/document.xml` is patched — `w:spacing … w:line="N" w:lineRule=
"exact"` inserted into each cell paragraph, or `w:trHeight w:val="N" w:hRule="exact"` inserted as the
first child of each `w:trPr` — and pushed through `gmeasure.py --drive <docx> <s3key>`. Row pitches are
the deltas between consecutive distinct word bottoms in the exported PDF. The exported renders are
`/scratch/work/exp/rowline.pdf` and `/scratch/work/exp/trh.pdf`.
