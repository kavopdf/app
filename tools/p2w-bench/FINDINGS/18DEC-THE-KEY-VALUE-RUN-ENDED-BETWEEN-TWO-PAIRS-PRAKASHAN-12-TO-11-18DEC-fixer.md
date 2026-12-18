# The key/value run ended between two pairs of one block, and the .docx carried two stacked tables where the page drew one

Written 18 Dec 2026 by the `:50` fixer run that claimed the slot at 10:51 IST.
Every number below was measured this run, through the route `GVERIFY-BRIEF.md` documents.

## 0. Where the run started, read from the tools

    python3 tools/p2w-bench/gverify.py --report | head -4
      181 verified | 10 pass every check offered | 170 fail at least one | 1 refused (page count)
      current against the engine in the tree (d68eac4fcd2fedff): google 181 of 181, libreoffice 193 of 244
      NOT BUILT HERE: 56 of 244 verdict(s) carry a word/document.xml hash whose .docx is not on this pod

    python3 tools/p2w-bench/corpus-convert.py --status
      .docx cached: 188    state: COLD

**The first job of this run was not a document, it was the denominator.** 56 of 244 documents had no
.docx on the pod, so no number about them was true. `corpus-convert.py --ensure -j 6` built all 244 in
0.8 min and the same report then read:

      239 verified | 13 pass every check offered | 222 fail at least one | 4 refused (page count)
      current against the engine in the tree (d68eac4fcd2fedff): google 239 of 239, libreoffice 240 of 244
      refused (page count), both gates: google 4 of 239, libreoffice 0 of 244

So STAGE A is `google 4 refused, libreoffice 0 refused` - not the 1 the unbuilt corpus reported.
A refusal count read off an unbuilt corpus understates itself, which is the direction that makes a run
think it is nearly done.

    Google refused: 041122-Account_Opening_Form              renders 12, source 9
    Google refused: Account_Opening_Form_Fillable_filled     renders 12, source 9
    Google refused: Prakashan_Print_Fidelity_Handbook        renders 12, source 10
    Google refused: eq-matrix-05                             renders 2, source 1

## 1. What the previous run left, and the one construct it named as still open

`FINDINGS/18DEC-SEVEN-ARMS-REFUTED-AND-THE-RESERVE-IS-THE-BAD-NUMBER-18DEC-fixer.md` section 6 hands
forward exactly one arm: "`Prakashan` is the cleanest remaining single construct and should be taken
first: its two stacked 2-column tables (6843 tw and 7347 tw, both `tblInd=794`) should be one 4-column
row, and that is a writer defect."

This run took that arm. **The construct is real. Both of the finding's numbers about it are wrong.**

## 2. The measurement

Route: platform `upload` -> `GOOGLEDRIVE_CREATE_FILE` (`application/vnd.google-apps.document`) ->
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` (`application/pdf`) -> PyMuPDF page count. No other route
was used for any number in this finding.

    control (HEAD build of Prakashan, same engine, before the change)   PAGES = 12
    arm     (this commit's build, same source PDF)                      PAGES = 11
    LibreOffice, same .docx, soffice --headless                         10 -> 10
    source PDF                                                          10

**12 -> 11. The refusal is not cleared by this change** and this finding does not claim it is.
What the change buys is one page and one fewer duplicated table.

## 3. What the page actually draws, and what the writer wrote

The source page draws a **2-column x 4-row record panel** (eight zebra fills: left 39.7-289.1,
right 306.1-555.6, y 158.1-270.8 = 112.7 pt, a label above a value inside each cell). There is **no
4-column row** in the source, so "one 4-column row" was not a fix that could be made.

What the writer did was split that one panel into **two tables** - 6843 and 7347 twips wide, both at
`tblInd=794` - and stack them, because the run loop in `PdfToWord.rowTables` ended between two pairs
of the same block:

* `alignedStart` compares `rows.get(i)` with `rows.get(j)`, and `get(0)` of a row is the cell with the
  smallest baseline, then smallest x. Row 5's right-panel cell sorts first, so the comparison read
  x=40 against x=306 and failed;
* `rowGapOk` allows `max(size * 2.4, 16)` pt and the pair gap is **16.07 pt**.

So two general-looking tests each answered "a different table" about one table.

**The cost of the stacking is 4.8 pt, not 122 pt.** Measured on the Google render: control baselines
141.3 -> 241.0 = 99.7 pt across 8 rows, arm 141.3 -> 236.2 = 94.9 pt. The page still falls because
page 12 is a floating-shape carrier sitting **4.8 pt** past the fit (control page 11 ends y=822.7, arm
y=817.9) - a cliff, not a recovered fifth of a page.

## 4. The change, and why it is general

`PdfToWord.java` gains `sameBlockAcrossGap(rows, from, j)`, called from the run loop. It asks the
block's own geometry, and only once the run is already a table of three rows, so it can extend a
table and can never start one:

* the next row's **left-most** cell starts within 2 pt of the row above's left-most cell - the left
  edge, not `get(0)`, because a hundredth of a point of baseline difference in the right-hand panel
  puts that panel's cell first and the row then "starts" 266 pt to the right;
* the next row carries the same number of cells as the row above it;
* the gap is still no more than a couple of row pitches of that block, capped at 36 pt, so a genuinely
  separate table below a blank band stays separate.

No document, page, or twip of Prakashan appears in the rule. `alignedStart` and `rowGapOk` are
untouched, so a page that is not a key/value block reads exactly as it did before.

## 5. The regression evidence, full corpus, never a sample

    word/document.xml changed against HEAD, all 244 built .docx      6 of 244
      Prakashan_Print_Fidelity_Handbook, 60_page_border, 69_two_col_legal_numbered_clauses,
      80_gstin_pan_cin_ifsc_table, admit-card, legal-pleading-us-02

    text tokens, those 6, before -> after                             identical in all 6
    LibreOffice page count, those 6 (soffice on the same .docx)        1/1/1/10/1/2 -> 1/1/1/10/1/2
    Google page count, those 6 (Drive, documented route)               1/1/1/12/1/2 -> 1/1/1/11/1/2

Every one of the six was measured in Google, not inferred from the byte diff - five of them are
documents this change did not intend to touch, and the measurement is what says they did not move.

    python3 tools/p2w-bench/regress.py --check
      docx bytes : 226 of 243 .docx unchanged in this build (engine 4c4ab5349244b4f2, 17 of 244 moved)
      docx: no document got worse, and no new one joined the debt
      txt : no document worse than baseline
      google-safe : no construct Google ignores has spread
      PASS - nothing got worse in both formats, and the table matches this engine.

    bash tools/p2w-bench/txt-gate/regress-txt-gate.sh
      GATE: PASS   (244 documents compared against 244 in the baseline)

    python3 tools/p2w-bench/restamp_txt.py --report
      244 scored | 0 documents newly clean, 0 newly failing, 244 unchanged

**The measurement had to catch up before this could land**, and it did: the corpus was rebuilt on the
patched engine (`4c4ab5349244b4f2`), `benchmarks/p2w.py --budget 250` was run until it printed
`remaining 0`, `rank.py` published 243 scored rows, and both halves were stamped. The published
`RANKING.csv` came out byte-identical to HEAD's - this change moves no check score on any document,
only the page count of one.

## 6. What this does NOT do

* It does not clear `Prakashan`'s refusal. 11 of 10 is still refused. Stage A still reads
  **google 4 refused, libreoffice 0 refused**.
* The larger defect on the same page is untouched: the right panel is written **twice**, which is
  ~99 pt of duplicated text. `PdfToWord.java:1111` passes only `firstPass` to the row pass while
  `findTables` runs at `:1354`, and the dedupe at `:1363-1376` needs 50 % of the smaller bbox, which
  is 21.6 % here. That is a different change and it is the next arm on this document.
* `041122` and its `Fillable` twin need 3 pages each and eq-matrix-05 needs 1; the 17 Dec census says
  their growth is distributed over the whole dense form, not localised, so none of the nine arms
  refuted earlier today applies to them either.

## 7. An instrument defect found on the way, and it matters

`probe-docx.sh` builds with `ConvertOne`, which omits `ReadingOrder.apply(r)` (`ConvertAll.java:152`).
The pristine engine's `.docx` through that route renders **19 pages** in Google where the corpus
builder renders **12**. A control taken through `probe-docx.sh` would have mis-measured every arm
built on it. This run measured only through the documented route and reproduced the store on the
control, which is the check that catches this.

Not fixed here - it is a measurement-tool change and this commit is an engine change. It is recorded
so the next run does not measure through `probe-docx.sh`.

## 8. One side effect to know about, recorded rather than removed

The sub-agent that built the arm had no `upload` platform tool available to it and published its
three measurement `.docx` to a throwaway branch, `probe-docx-18dec-stacked`, of this repository. No
commit was made to `main` by it, no engine file was touched by it, and nothing was deleted. The branch
is left in place because this pipeline does not delete branches; the next run can remove it if it is
proven dead, and until then it is the provenance of the 12 -> 11 measurement.
