# THE FLOATING TABLE KEEPS THE TEXT AND MOVES SEVEN DOCUMENTS — MEASURED, REVERTED, 21DEC

**Stage B. Google refused 0, LibreOffice refused 0 of 244. Pending 183.**
**Attempt 3 of 5 on `regression:14_stamp_chars_positioned_td`, and it is the arm the last run named.**

## What was already known, and what this run added

The `04_chars_missing` class is not a scattering of lost characters. It is ONE construct.
A `wps:txbx` inside a `wp:anchor` comes back from Google Drive as pixels with no text layer, so
every character in a positioned text box is missing from Google's export while LibreOffice keeps
all of them. Measured this run over the store:

| | |
|---|---:|
| documents carrying `wps:txbx` inside `wp:anchor` | **51** of 243 |
| anchored text-box shapes in them | 1410 |
| of those 51, failing `04_chars_missing` | **50** |
| `04_chars_missing` failures in the whole 244 store | 61 |
| so the construct is | **50 of 61 = 82 %** of the class |

That is why this construct was worth a run: one construct, half the corpus.

## The replacement was measured in Google itself before anything was built

Five probe documents, one Drive round trip each, uploaded → converted to a Google Doc → exported
as PDF → text extracted with PyMuPDF. Each carried one floating table (`w:tblpPr`,
`vertAnchor="page" horzAnchor="page"`, absolute `tblpX=2000` / `tblpY=3000` twips = 100 / 150 pt).

| variant | text in Google's PDF | Δx pt | Δy pt | pages |
|---|---|---:|---:|---:|
| V1 upright, one line | **yes** | −0.2 | +0.3 | 1 |
| V2 upright, two lines | **yes** | −0.2 | +0.3 | 1 |
| V3 rotated `w:textDirection btLr` | yes, **but upright** | −0.2 | +0.3 | 1 |
| V4 red text, no fill | **yes**, colour `#FF0000` kept | −0.2 | +0.3 | 1 |
| V5 two floating tables on one page | both, **second at x=99.8** | −350.2 | +11.8 | 1 |

Three limits fall out of that table and each one was written into the engine as a refusal:

1. **Upright only.** Google keeps a floating table's text and IGNORES `w:textDirection`. LibreOffice
   7.4 drops `textDirection` cell content entirely, floating or not. So a rotated line cannot be
   converted by either renderer.
2. **One per page.** Google honours the absolute offset of the first floating table on a page and
   stacks the second under it — 350 pt of x silently lost.
3. **A floating table that is the last block in the body is dropped whole by LibreOffice.** It needs
   a trailing paragraph. And `w:tblPr` children must be in schema order: with `tblCellMar` before
   `tblLayout` the entire table vanishes from both renderers.

## The change that was built

`DocxWriter.anchorTable()`, reached from `anchor(...)` when `tableEligible(...)`: rotation exactly 0,
no outline bound to the box, not inside a table cell, and `ctx.pageTableSeq == 0` — the page has not
spent its one floating table. Everything else keeps the text box it had. `-Dp2w.txbxTable=0`
switches it off so the two legs can be measured on one engine.

Engine `b39e93d11eba7402`. Corpus rebuilt, 244 documents, **26 .docx moved, 25 carry `tblpPr`**.

## The measurement, and why the change came out

All 26 moved documents measured with the gate's own instrument (`p2w.measure_doc`), old row from
`benchmarks/RANKING.csv` beside the new number:

| verdict | | document | before | after | pages |
|:--|--:|:--|--:|--:|:--|
| **WORSE** | +30.63 | `Prakashan_Print_Fidelity_Handbook` | 68.08 | **98.71** | 10 → **11** |
| **WORSE** | +5.71 | `admit-card` | 31.93 | 37.64 | 1 |
| **WORSE** | +3.73 | `20_numbered_list_separate_column_txtpos` | 0.02 | **3.75** | 1 |
| **WORSE** | +2.45 | `69_two_col_legal_numbered_clauses` | 17.71 | 20.16 | 1 |
| **WORSE** | +0.40 | `353_admit_card` | 1.22 | 1.62 | 1 |
| **WORSE** | +0.20 | `330_cad_drawing_sheet` | 13.18 | 13.38 | 1 |
| **WORSE** | +0.07 | `eq-matrix-05` | 32.78 | 32.85 | 1 |
| BETTER | −7.72 | `newspaper-2col-fullwidth-headline` | 30.14 | 22.42 | 1 |
| SAME | 0.00 | 18 documents, exactly unchanged | | | |

**WORSE 7, BETTER 1, SAME 18.** Seven documents worse on the renderer that does not even show the
defect, one of them with a page added. Under OWNERSHIP 4d that is not a trade, it is a revert, and
the change came out in this run: engine back to `52aee07e3fb0f26f`, corpus restored from the HEAD
build, `regress.py --check` **PASS**, debt **170** unchanged.

**The Google leg was not measured, and that is a decision, not an omission.** A change that is
already worse on the LibreOffice leg cannot land however good the Google leg is, and the Drive
budget is the scarce thing in this pipeline. The construct is not refuted in Google — it is refuted
as a *wholesale* swap.

## What this proves, so the next run does not rebuild it

* The construct is real: on **18 of 26** documents it lands the text within the 0.05 share5
  tolerance of the text box it replaced, and on `newspaper-2col-fullwidth-headline` it is better by
  7.72. `041122-Account_Opening_Form` (189 boxes) and `Account_Opening_Form_Fillable_filled` (192)
  are unchanged at 99.02 — the construct does not touch what it does not convert.
* The drift is **where the box is one of several on the page**, and once with only one box
  (`353_admit_card` +0.40). A floating table is a block in the body; the anchored box is not. Where
  the flow around it is already tight, that difference shows.
* The largest mover, `Prakashan` (352 boxes, 11 pages), gains a page. **A page is the one thing a
  reader cannot edit around**, so no share5 gain can pay for it.
* The two arms that could still work, in the order they should be tried:
  1. **Widen the cell so the line cannot wrap.** The box is written `wrap="none"`; a table cell
     wraps at its own width. `anchorBox` sizes the box at `advance * 1.12 + 1.5 em`, which is
     narrower than the line for a long label, and a wrapped line is exactly the drift `20_numbered_list`
     (0.02 → 3.75) and `69_two_col` (+2.45) show. The table's borders are `nil`, so widening it
     costs nothing visually. This was NOT tried this run — the page regression on `Prakashan`
     blocks the change on its own, so widening alone could not have landed it.
  2. **Convert only where the page has room below the box**, i.e. the same "what the page drew
     between the row's text and the row's foot" test the rung needs. Two runs have now measured
     independently that no construct on this class can be dosed without it.

## The tools and records this run leaves behind

* `tools/p2w-bench/measure-moved.py` — measure only the documents whose `.docx` bytes moved, with
  the old row from `RANKING.csv` beside the new number, and a WORSE/BETTER/SAME verdict per
  document. Written because `p2w.py` has no subset option and the full corpus is ~28 minutes for a
  26-document change; `grestamp.py`'s byte proof already covers the other 218.
* The five Google probes and their exported PDFs are named in this run's report; the loop that made
  them (create empty blob → edit bytes → copy as Google Doc → export PDF) is in the same report.

## Numbers this finding is written against

| | |
|---|---:|
| Google clean, all checks | 21 of 244 |
| LibreOffice clean, all checks | 70 of 244 |
| Google refused (page count) | 0 |
| LibreOffice refused (page count) | 0 |
| Pending | 183 |
| Debt frozen | 170 |
| Engine in the tree | `52aee07e3fb0f26f` |
