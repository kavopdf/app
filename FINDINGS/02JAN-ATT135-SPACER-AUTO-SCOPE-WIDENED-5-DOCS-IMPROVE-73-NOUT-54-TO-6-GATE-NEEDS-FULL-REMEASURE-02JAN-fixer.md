# Attempt 135 (2 Jan, fixer) - the spacer-auto construct widened to documents with drawings

**Stage C, class `18_displacement`. Google 48 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR.
Outcome: MEASURED AND IMPROVING, NOT LANDED - the commit gate refuses an engine change until the
docx table is re-measured on the new engine, and that is a full-corpus measurement the slot did
not have. The patch is saved at
`PATCHES/ATT135-SPACER-AUTO-WIDENED-ANCHORS-LE2-GAP200-02JAN.patch`. Tree reverted to HEAD.**

## What the change is

The landed spacer-auto construct (attempt 112/114, `DocxWriter.java:2696`, `:10688`) writes the
body-level empty `w:lineRule="exact"` spacer as `w:before = spacerTw - 27`, `w:line = 27`,
`w:lineRule="auto"`: Google charges an exact line `max(2.65 pt, 2.29 x declared)` and an auto line
`(w:line/240) x 2.65`, so the 2.65 pt floor is the excess, and LibreOffice lays the sz=2
paragraph's own 1.35 pt box either way, so the arm is neutral in LO.

Its document scope is `!w:drawing && !w:pict` (attempt 112: all 22 losers carried drawings).
**44 of the 44 solo-18 documents carry a `w:drawing`** (census this run: 43 of 44 have anchored
shapes, 0 have anchored text), so the construct never fired on the class it was built for.

The arm widens the scope by one docx-visible predicate, read off the first-pass bytes:

    anchored shape count (`<wp:anchor`) <= 2      AND     spacer gap > 200 tw

`<= 2` excludes every grid (342 37, 303 23, 306 95, 341 301) - 59_shape_anchor convicts when a
block of text moves against the drawn box that ENCLOSES it, and a box that encloses one line is
one or two rectangles. The 200 tw gap floor was measured, not guessed: the first build without it
moved 11 documents and the gate named two losers - `74_balance_sheet_indented_subitems` (gap 65
tw, runs out 44 -> 45) and `report-2col-table-spanning-both-columns` (gap 163 tw, 19 -> 38) -
while the other nine (gaps 70..419) all improved.

## Measured, Google + LibreOffice, release `p2w-att135b-02jan`, suffix `att135b`

Seven documents' `word/document.xml` moved. Before = HEAD (engine 67b6838169db6e7a), after = the
arm. Every number below is a `gone.py` Google render, collected with the check's own code.

| document | HEAD med_dy | ARM med_dy | HEAD n_out | ARM n_out | HEAD worst | ARM worst | checks |
|---|---:|---:|---:|---:|---:|---:|---|
| 73_marksheet_subject_marks_grade | 4.1 | **0.3** | 54 | **6** | 8.0 | 4.3 | 41/42 both |
| table-with-no-header-row | 11.1 | **6.5** | 196 | **180** | 371.7 | 197.3 | 46/47 both |
| 72_bank_statement_no_rules_right_amounts | 17.1 | **13.3** | 73 | **68** | 46.2 | 42.4 | 40/42 both |
| text-held-twice-shadow-text | 40.2 | **36.5** | 43 | 43 | 41.2 | 37.5 | 43/47 both |
| 40_devanagari_shaping_font | 17.6 | **13.9** | 50 | 50 | 57.2 | 61.0 | 45/47 both |
| 25_signature_block_underscores_txtpos | 9.8 | **6.5** | 26 | **24** | 47.4 | 54.5 | 41/42 both |
| itr-computation-with-slab-table | -38.7 | **-48.7** | 114 | **108** | 138.2 | 148.1 | 44/47 both |

**No document lost a check. No document got worse in the gate's own sense** (`regress.py --check`
prints "docx: no document got worse, and no new one joined the debt"). The two documents the first
build (anchors<=2, no gap floor) cost - 74 and report-2col - are excluded by the 200 tw floor and
are byte-identical to HEAD again.

**73_marksheet_subject_marks_grade is two runs from CLEAN**: n_out 6 against a budget of 4, the
six remaining out-runs all in the table's HEADER row at +4.3 pt (`Code Subject Max Secured Grade
Result`); every other run on the page is inside tolerance. Its header row is `trHeight 400
atLeast` (laid 20.25) with cell content `before 200 tw + 9 pt line` = 20.35, and the source pitch
from the last flow line to the header baseline is 32.0 pt against Google's 36.01. That is the
next construct to measure on this document, and it is worth one attempt: it is the only
solo-18 document the class has been one step from CLEAN.

## Why it did not land

`regress.py --check` after the measurement:

    ENGINE CHANGED (docx): table measured on 67b6838169db6e7a, the tree is 8eaed717a7692fbb
    An unmeasured change is not a pass. Re-measure, then --stamp.

and `regress.py --stamp` refuses too ("benchmarks/RANKING.csv is older than the last engine
change"): the table is published by `rank.py` from a full-corpus LO render, which this pod does
not have (`/scratch/work/p2w/dist2` is empty; the pod was cold). Attempt 114 landed the same kind
of change by re-measuring the docx table 243/243 on its engine first.

**The next run that takes this patch must: apply it, build, `corpus-convert.py --ensure`,
`python3 tools/p2w-bench/rank.py` (or the corpus-slice path that produces the LO renders), then
`regress.py --stamp` and `--check`.** Everything else about the arm is measured.
