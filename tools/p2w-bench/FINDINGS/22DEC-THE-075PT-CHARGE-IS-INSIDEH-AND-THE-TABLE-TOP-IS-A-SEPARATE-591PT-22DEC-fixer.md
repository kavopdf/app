# The 0.75 pt/row charge is `insideH` alone — and the table top carries a separate, pre-existing +5.91 pt that the border arm cannot touch

**22 Dec 2026, fixer slot `:50`, Stage B** (Google refused **0** of 243, LibreOffice refused **0** of
244, pending **179**). Engine in the tree `bd92cc904b0c3beb`, **unchanged by this run**: no patch is
landed, and §6 says why in one line.

Every number below came out of a live Google Docs render this run, through `gmeasure.py` →
`verify_google.py`, on `table-with-no-header-row` (1 page, 215 matched runs, 26 table rows). Five
byte-edited variants of the same HEAD `.docx` plus a HEAD control. Nothing else in the tree changed.

---

## 1. The control reproduces the committed verdict to the digit

    probe-head-control (HEAD .docx, unmodified)
    GOOGLE 41/42  fail 18_displacement  med_dy 11.1  worst_dy 371.7  n_out 196  budget 11

`benchmarks/gverify/table-with-no-header-row.json` says `med_dy 11.1 / worst_dy 371.7 / n_out 196`.
The loop is a control, not a new variable — so the five arms below are comparable to it.

## 2. The charge is `insideH`, not "borders" and not the outer box

Row pitch, read off the export as the baseline distance between consecutive date cells (source
draws **18.40 pt**, exactly, on all 25 gaps):

| arm (only the named bytes differ from HEAD) | row pitch | rules drawn | verdict |
|---|---|---:|---|
| **HEAD** (all six `w:tblBorders` single) | **19.15 / 18.90** | 27 | the state being fixed |
| all six → `nil` **except** `insideV`+`left`+`right` (verticals kept) | **18.40 / 18.15** | 0 horizontal | charge gone, rules gone |
| all six → `nil` **except** `top`+`bottom`+`insideH` (horizontals kept) | **18.40 / 18.15** | 0 | charge gone |
| `insideH` → `nil`, row separators re-drawn as `w:pBdr/w:bottom` on each cell's last paragraph (outer box kept as table borders) | **18.40 / 18.15** | **26, at 104.5, 123.5, 141.5 …** | **charge gone, rules kept** |
| same + `w:vAlign="top"` on all 208 cells | 18.40 / 18.15 | 26 | `vAlign` moves nothing — refuted |

Two things are new here and both are measured, not argued:

1. **Any relaxation of the six-sided grid removes the charge**, so the 0.75 pt is not the width
   (`sz=2/4/8` were already identical, 20 Dec) and not the outer box — it is the presence of the
   full grid. The narrowest form that keeps every rule the page drew is: **`insideH` as
   `w:pBdr/w:bottom`, everything else unchanged.**
2. **`w:pBdr` is free.** In that arm Google lays the source's 18.40 pitch *and* draws the 26 row
   separators at 104.5, 123.5, 141.5 … — the source draws them at 104.92, 123.32, 141.72. The
   separators land within 0.42 pt of where the page drew them, and cost nothing.

## 3. What the arm does and does not do to the check

    probe-pbdr-insideh   med_dy 4.6  worst_dy 205.6  n_out 212   (HEAD: 11.1 / 371.7 / 196)
    probe-pbdr-horz      med_dy 3.9  worst_dy 207.1  n_out 210
    probe-pbdr-valign    med_dy 3.9  worst_dy 207.1  n_out 210

**The drift is gone and the document still fails.** `med_dy` falls 11.1 → 4.6 because 0.75 pt × 25
rows is no longer spent; every remaining run is out by a **constant**, and a constant 5.9 pt is
outside a 7.4 pt run's 2.59 pt tolerance, so `n_out` rises rather than falls.

## 4. The constant is pre-existing, and it is the table TOP — not the borders

First data-row baseline in each render, against the source's **97.12**:

| render | first baseline | delta | last baseline |
|---|---:|---:|---:|
| source PDF | 97.12 | — | 557.1 |
| **HEAD** | **103.03** | **+5.91** | 579.28 |
| `insideH`→`pBdr` | **103.03** | **+5.91** | ~563 |
| all-horizontal→`pBdr` | 102.28 | +5.16 | — |

The arm did not introduce the offset: HEAD and the arm put the first row at the same 103.03. The
whole table — its first drawn rule too, HEAD 92.5 vs source 86.52 — sits **5.9 pt low**, and that is
the paragraph immediately above the table:

    <w:p><w:pPr>… <w:spacing w:before="172" w:after="0" w:line="75" w:lineRule="exact"/></w:pPr></w:p>

an empty spacer declaring 8.6 pt of `before` and a 3.75 pt line. This is the construct
`FINDINGS/TABLE-START-IS-THE-SPACER-PARAGRAPH-AND-GOOGLE-CHARGES-IT-A-FLOOR-21DEC-fixer.md` and
`THE-SPACER-SPEND-100-ARM-IS-REFUTED-ON-GOOGLE-20DEC-fixer.md` already name, now measured as the
**exact remaining term** on this document: the drift arm removes 0.75 × i, the spacer owns the 5.9.

So this document needs **both** halves, and neither is a substitute for the other.

## 5. What this changes about the class

`18_displacement` is 217 of 244 documents and 47 documents fail it *and nothing else*. Those 47 are
**not one class**: scanned through their `.docx` this run, **14 of the first 20 carry no `<w:tbl>` at
all** (`413_tagged_pdf_actualtext`, `31_times_body_arial_headings`, `310_court_judgment`,
`334_patent_document`, …), so the ruled-row charge explains the ruled-table subset only. For the
table subset the recipe is now complete and numeric:

    residual_i = 0.75 × (ruled rows above i)   <- removed by insideH -> w:pBdr   [measured, §2]
               + table_top_offset              <- the spacer paragraph        [measured, §4]

## 6. Why nothing is landed — said plainly

The `insideH`→`pBdr` arm is the first form of the border family that fixes the pitch **without
deleting a rule the page drew**, and it is the form a landing run should take. It is not landed here
because it **clears no document on its own**: the one document it was measured on still fails
`18_displacement` (n_out 196 → 212), and landing it would rewrite the `word/document.xml` of every
ruled table in the corpus — a page-count risk paid for zero documents. Under OWNERSHIP a patch that
moves no document towards the goal is not a patch, it is a trade.

The landing shape for the next attempt, in one line: **apply `insideH`→`w:pBdr/w:bottom` together
with the table-top correction on the same build, and measure both renderers on the ruled-table
subset before the full corpus.**

## 7. Instrument notes for the next run

* `gmeasure.py --drive <name> <s3key>` is the one-document Google loop, and it needs the platform
  `upload` tool first (`toolkit="googledrive"`, `tool_slug="GOOGLEDRIVE_UPLOAD_FILE"`). It kept all
  five exports in `/scratch/work/exp/`.
* `verify_google.py <source.pdf> <export.pdf> --json out.json` scores them; the `18_displacement`
  detail carries `med_dy`, `worst_dy`, `n_out` and `out_runs` — read `out_runs`, not `med_dy`, to
  tell a constant from a drift. This run's mistake in three earlier arms was steering by `med_dy`
  alone.
* Five probe Docs were left in `p2w-exp-12dec` (the no-delete rule stops this run removing them).
