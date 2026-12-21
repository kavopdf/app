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

---

# PART TWO (same run, 25 min later): the table-top term has a fix, and it takes this document from 196 out-runs to 4

The table top is a **spacer paragraph** whose `w:line` Google does not honour. Declared:

    <w:spacing w:before="172" w:after="0" w:line="75" w:lineRule="exact"/>

8.6 pt of `before` and a 3.75 pt line = 12.35 pt declared; the source draws **12.0 pt** between the
title baseline (74.52) and the table's top rule (86.52). Google lays **19.9 pt** — it ignores the
3.75 pt `exact` line on an empty paragraph and uses its own box, ~11.3 pt, keeping `before`.

So the term is `before − (Google's box − declared line)`. Three renders, same document, only that
one attribute changed:

| `w:before` on the spacer | first rule (source 86.52) | med_dy | worst_dy | **n_out** |
|---:|---:|---:|---:|---:|
| 172 (HEAD) | 92.5 | 11.1 | 371.7 | **196** |
| 14 | 84.5 | 5.2 | 194.8 | **156** |
| **55** | ~86.4 | −1.2 | 211.5 | **4** |

55 twips is the value the two measurements interpolate to (158 twips of `before` moves the table
8.0 pt; 5.91 pt needs 117), and it lands the table where the page drew it.

## The two fixes together

    insideH -> w:pBdr/w:bottom   (row drift 0.75 pt/row -> 0)
    spacer w:before 172 -> 55    (table top +5.91 -> ~0)

    HEAD           med_dy 11.1   worst_dy 371.7   n_out 196   budget 11
    both           med_dy -1.2   worst_dy 211.5   n_out   4   budget 11

**`n_out` is 4 against a budget of 11 — the page passes on the out-run count.** It still fails
`18_displacement` on one thing only: `worst/tol > TAIL_FACTOR 2.0` (`211.5 / 2.24 = 94`), and that
211 pt run is **not the table**:

| | source y | render y |
|---|---:|---:|
| `Vehicle log sheet · MH-12-KT-4471 · October 2026` | **816.38** | **604.94** |
| `Page 1 of 1` | 816.38 | 604.94 |

The page footer is emitted as the **last body paragraph** — the package has **no `word/footer1.xml`
at all** (`[n for n in z.namelist() if 'footer' in n]` returns `[]`) and the text sits in
`word/document.xml` immediately before `<w:sectPr>`. So it lands wherever the flow has reached
(605) instead of in the bottom band (816), and the pairing reports −211.5. This is a third term, it
is present at HEAD (worst 371.7), and neither table fix can move it.

That also explains why `table-with-no-header-row` was never going to be cleared by a table arm: it
carries a **body-emitted footer**, and the footer is worth more of the check than the table was.

## The three terms, and who owns each

    residual = 0.75 x (ruled rows above i)    row drift      -> insideH -> w:pBdr        [measured, fixed]
             + spacer_before - Google box     table top      -> spacer 172 -> 55        [measured, fixed]
             + 211 pt                          page footer    -> emit a w:footer part   [measured, NOT fixed]

Nothing is landed by this run: the first two are byte-level fixes on one document, and the third has
no owner yet. A landing run must do all three on one build, because two of three still fails the
document (n_out 4 but `worst` 211), and the corpus-wide page-count risk of the border change has to
be paid once, not twice.

## Addendum: the body-emitted footer is not one document's accident

A second document was rendered to check whether the footer term generalises.
`07_stamp_over_table`: source footer at **805.9**, package carries **no footer part**, text is in the
body — and Google lays its two halves **20.7 pt and 240.4 pt apart from the page's line**:

| run | source y | Google y | delta |
|---|---:|---:|---:|
| `Kaveri Textiles · Invoice KT/JW/2025/2211 · GSTIN …` | 805.9 | **785.2** | -20.7 |
| `Page 1` | 805.9 | **565.6** | **-240.4** |

Two documents, two different footer failures: `table-with-no-header-row` moves the whole foot line up
211 pt, `07_stamp_over_table` splits the line — the left text stays near the band and the tab-aligned
page number is thrown 240 pt up. Both packages have `[]` for `[n for n in z.namelist() if 'footer'
in n]`.

The population, screened not proved: **151 of 244** packages carry no footer part, and **70** of those
have text inside the source page's bottom 8 % band. The screen cannot tell a footer from a footnote or
a legal line, so 70 is an upper bound — but two of two measured are real, and the term is worth more
of `18_displacement` on those documents than the table was.

## Addendum 2: the same arm on a second ruled table — 25 out-runs to 10, and it COSTS a check

`370_offer_letter` (1 page, 1 table, 8 rows, all six `w:tblBorders` single, spacer
`before="147" line="64" exact`), the same two edits (`before` 147 -> 0 because 147 - 162 would go
negative, and `insideH` -> `w:pBdr` at the page's own `sz=3` / `808080`):

| | committed (HEAD) | arm |
|---|---:|---:|
| `18_displacement` | fail, **med_dy 12.3, n_out 25** | fail, **med_dy 2.2, n_out 10, worst_dy 4.8** |
| page count | 1 of 1 | **1 of 1** |
| checks failing | `18_displacement` | `18_displacement`, **`60_text_column_right_edge`** |
| verdict | 41/42 | **40/42** |

The geometry improves a lot - `med_dy` 12.3 -> 2.2, `worst_dy` down to 4.8, out-runs 25 -> 10 - and
the document is still **worse** by the rule that matters: it gains `60_text_column_right_edge`
(`source 0, render 1`). So on this document the border relocation costs a check even though it fixes
the drift, and on `table-with-no-header-row` it clears nothing on its own.

**That is the third independent reason not to land it blind**, and it is the one a landing run has to
answer first: `insideH` -> `w:pBdr` changes what the column detector sees, and the page's own rules
stop being table borders. The two-document evidence now reads: pitch fixed on both, out-runs 196 -> 4
and 25 -> 10, documents cleared **0**, checks lost **1**.
