# The row growth is per-paragraph, and the 1 pt text is drawn at 2.2 pt — two measurements, no refusal cleared

19 Dec 2026, fixer run that claimed at 11:00 IST. Row: `00_page_count` (STAGE A — Google refused 3,
LibreOffice refused 0). Engine in the tree `76ea28c21e01ef34`, corpus 244, 244 of 244 rows current.

Two arms were built and measured in Google this run through the documented route
(`probe-docx.sh` → `probe-docx` branch → Drive → export PDF → PyMuPDF), each on its own content hash.
Both were docx-level arms on `041122-Account_Opening_Form`; **no engine byte was changed**, so
`regress.py --check` is unaffected and nothing is landed.

**The instrument is now trustworthy, and that is worth recording first.** A fresh `ConvertOne` build
of 041122 plus `postpass.py` reproduces the store's HEAD probe byte for byte (content hash
`6cc441f2`), and that build renders **11 pages, 24/47** — exactly what `benchmarks/gverify/` holds.
The post-pass fix of 19 Dec (probe-docx.sh step 1b) is what makes this true; before it the probe
measured 14 pages for the same document.

---

## 1. The previous run's named settling measurement: the missing `w:sz` is NOT the growth

`THE-PAGE-FIT-MODEL-WAS-THE-BUG-AND-IT-STILL-CANNOT-CLEAR-041122-19DEC-agent.md` §4c asked for
exactly one measurement:

> put `<w:sz w:val="2"/>` on row 22's cell-1 run, render through `probe-docx.sh`, and read page 8's
> ink. If it falls from 432.6 to ~277 pt, the mechanism is confirmed.

It was done, and it was done wider than asked: **every text-bearing run in the document that carried
no `<w:sz>` at all got `<w:sz w:val="2"/><w:szCs w:val="2"/>`** — 23 runs, including the 3,159-character
`Verification` run in row 22 that the finding names. Content hash `220d91a5`.

    arm                                   Google pages   page 7 ink   page 8 ink
    HEAD bytes (content 6cc441f2)              11          684.6 pt     433.9 pt
    every text run given sz=2 (220d91a5)       11          836.4 pt     482.3 pt

**The page count does not move, and page 8's ink goes UP, not down to 277 pt.** The spill is not one
row being laid at Google's 12.2 pt box instead of its declared 1 pt: with the size declared, the
`Annexure` table's rows still fill page 7 to 836.4 pt and still overflow to a second sheet, carrying
587 words instead of 523. The mechanism in §4c of that finding is refuted for this document.

What the arm did prove is the direction: making those runs smaller made the rows shorter, so one more
table row fitted on page 7 (ink 684.6 → 836.4) — the table is content-driven, and the section is
still more than one sheet tall.

## 2. The declaration is not the lever, measured a third time

    arm                                                Google pages
    HEAD bytes                                              11
    row 44 w:trHeight 4630 -> 3000, row 45 827 -> 400     11
      (103.35 pt taken out of segment 7's declarations)

Segment 7's rows (21–45 in `word/document.xml`) sum to **845.05 pt** of declared `w:trHeight` on a
body of about 820 pt — 25 pt over, and the arm removes 103 pt, so if declarations were honoured the
section would fit one sheet and the document would read 10. It reads 11. This is the third
independent measurement of the same fact (the 19 Dec `+60 pt margin` and `greedy shave` arms are the
other two): **a row above its content is laid at its content, so no shave of `w:trHeight` moves a
page.**

## 3. NEW: what the rows actually measure, from the render's own borders

The tables carry `w:border` rules, so every row boundary is in the export as a horizontal line. Page 7
of the HEAD render, measured from `get_drawings()`:

    declared (pt)   laid (pt)   count   excess
     17.2 - 17.4      18.0       13      +0.7     <- the 0.75 pt bucket Google rounds a row up to
     41.0             52.0        1     +11.0
     84.1            107.0        1     +22.9
     41.0         57.0 / 58.0      3     +16 to +17

The excess is not uniform, so it is not a rounding artefact and not a margin. It tracks **the number
of paragraphs in the row**: the rows that lay at their declaration are the ones with two
near-zero-height paragraphs and one tall one; the rows that grow by 11–32 pt are the ones with five
paragraphs. That is a per-paragraph charge of about 3 pt on the multi-paragraph rows, and it is the
256 pt that separates segment 7's 845 pt of declarations from the 1,048 pt it occupies in the render.

## 4. NEW: the 1 pt text is DRAWN at 2.2 pt, and that is the per-paragraph charge

The same export, span sizes by page:

    page 7   10.0 pt: 1,662 chars     2.2 pt: 1,522 chars
    page 8   10.0 pt: 1,610 chars     2.2 pt: 1,574 chars
    page 9    2.2 pt: 2,337 chars    10.0 pt:   191 chars

The document declares `<w:sz w:val="2"/>` — 1 pt — on 1,211 runs. Google draws it at **2.2 pt**.
That is the clamp already on record in this repo ("Google clamps sub-2.25 pt to 2.25 pt, text 1.80×
wider", attempt 45). The writer's flow model builds every one of those paragraphs from a 1 pt line
box; Google lays a 2.25 pt one, which is 2.25× the width and therefore wraps more lines than the model
counted. 426 of the document's 718 exact-line paragraphs declare a line box smaller than the run
inside them, and every one of them is a line box Google overruns.

**So the whole of the Google/LibreOffice difference on this document is one construct Google does not
honour: a font size below its clamp.** That is non-negotiable 4 ("no construct Google ignores") in its
purest form.

## 5. And the honest fix is closed by the hard rule, which is why nothing is landed

The obvious repair — declare the size Google will actually lay, `w:sz w:val="5"` (2.5 pt), instead of
`2` — was already measured on the whole size curve at attempt 45, on this document:

    declared size (pt)   1.0    2.0    2.5    4.0    6.0
    Google pages          12     10     10     10     15
    LibreOffice pages      9     10     10     10     12

Declaring 2.5 pt takes Google from HEAD's 11 to 10 and takes **LibreOffice from 9 to 10** — the
source has 9, so LibreOffice goes from page-count-clean to page-count-refused. OWNERSHIP §4d (19 Dec)
forbids a change that makes any document worse on any check on either renderer, and a new refusal is
the worst kind of worse. The arm is therefore closed, not parked: **any size that makes Google stop
clamping also makes LibreOffice lay the text wider than the source drew it.**

## 6. What is left, stated so the next run does not rebuild any of the above

* Do not re-test "give the unsized run a size" — measured this run, 11 → 11, page 8's ink up.
* Do not re-test "shave the declaration" — measured three times, 11 → 11.
* Do not re-test the size curve — attempt 45 has it, and its only improving point costs LibreOffice a
  refusal.
* The remaining 256 pt on segment 7 and 95 pt on segment 8 are a **line-box** deficit: the paragraphs
  are laid by Google at a box 2.25× the one the writer charged, and no declaration above them can
  absorb it. A fix has to make the writer's flow model and Google agree on the box for text below
  2.25 pt — either by not emitting sub-clamp text at all (which changes what the document says, and
  needs the source's real size for those runs, which this document does not carry: they are the runs
  with no measurable size) or by charging the clamp in `fitPage`, which is the charge family attempt
  119 double-counted and 17 Dec closed.

`regress.py --check` is unaffected: the engine tree is byte-identical to HEAD this run.

## 7. NEW, and it is where the work actually is: the table has no columns

Measured from the same two files, page 7, vertical rules only (`get_drawings()`, lines and thin rects):

    source page 7    5 vertical rules   40.9  216.6  222.1  318.7  415.5   -> 4 columns, 375 pt wide
    render page 7    4 vertical rules   22.5   40.5  572.5  594.5          -> 1 column, 532 pt wide

The source's `FORM NO.60` table is four columns inside a 375 pt band ending at x=415.5. The render's
table is **one cell** across a 532 pt band ending at x=572.5 — 157 pt wider than the source and with
no internal dividers at all, which is why `60_text_column_right_edge` reads 9 and `62_table_columns`
reads source 23 / render 14 for the document as a whole.

That is the mechanism behind everything above, and it is structural rather than a shave:

* three of the source's four columns' text is laid into one cell, so the row's content is the
  concatenation of three cell flows, wrapped against a column 42 % wider than any of the source's;
* the writer's row height is measured from the source's 375 pt band while the cell it writes is
  532 pt wide, so the declaration and the content are computed against different geometries;
* no `w:trHeight` and no `w:sz` on that geometry can reconcile them, which is exactly what §1, §2 and
  attempt 45 measured.

**The next run's arm is the table column model on these three forms, not another row or size trick.**
`62_table_columns` (source 23, render 14) and `66_table_cell_width` (source 9, render 3) are the two
checks that name it, and they are already in the 42. It is a bigger arm than a shave and it is the
only one left that changes what Google lays rather than what it is asked to lay.

### 7b. The docx side of the same measurement, so the next run starts at the grid

`word/document.xml` of the same build, the table that carries the Annexure (`tbl19`):

    <w:tblGrid>  6 columns, widths in pt   18.0  16.0  327.0  68.0  61.0  60.0   = 550 pt
    rows         33, cells per row        5, 5, 6, 6, 6, 6 ...

    the page's own rules on source page 7   40.9 | 216.6 | 222.1 | 318.7 | 415.5
      -> 4 columns of 175.7, 5.5, 96.6, 96.8 pt, band 375 pt wide, right edge x=415.5

The source's second column is a **5.5 pt sliver**; the writer's third column is **327 pt**. The
writer's grid is 550 pt wide against the page's 375 pt, its right edge lands at 572.5 instead of
415.5, and the row's text is laid in a column 3.4× wider than the one the page put it in — which is
why the row is measured as content-driven and why every shave and every size lands on nothing.

This is the arm: **the column widths of a ruled form table.** The evidence is in two places already
in the 42 checks (`62_table_columns` source 23 / render 14, `66_table_cell_width` source 9 / render 3)
and now in the grid itself. It is bigger than a shave and it is the only remaining thing that changes
what Google lays rather than what it is asked to lay.

### 7c. The recipe, so the grid measurement costs two minutes and not a run

    import pymupdf
    d = pymupdf.open(corpus_pdf); p = d[page_index]
    ys, xs = set(), set()
    for dr in p.get_drawings():
        for it in dr["items"]:
            if it[0] == "l":                       # a drawn line
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 0.6 and abs(a.x - b.x) > 50: ys.add(round(a.y, 1))   # row rule
                if abs(a.x - b.x) < 0.6 and abs(a.y - b.y) > 20: xs.add(round(a.x, 1))   # column rule
            elif it[0] == "re":                    # a thin filled rectangle is a rule too
                r = it[1]
                if r.height < 1.5 and r.width  > 50: ys.add(round(r.y0, 1))
                if r.width  < 1.5 and r.height > 20: xs.add(round(r.x0, 1))
    # gaps between consecutive ys are the page's row heights; gaps between consecutive xs are its columns

**And a warning for whoever tries to automate it: an edge count is not a column count.** A run built
that tool this run and abandoned it, because the same band also holds the edges of text boxes, filled
bands and every form box: `041122` page 7 draws 5 column rules for the Annexure table, and a naive
count of every vertical edge inside that table's x-band reads **15**, and inside the whole page's
band reads **170**. Any rule of the form "the page draws N vertical edges, so the table has N
columns" is wrong on this document by an order of magnitude. The columns have to be attributed to
the table by the row rules that cross them, not by their x alone.

---

## 8. The landed fix, and the proof that it is the right one

`tools/p2w-bench/round.py:892` already says, in its own words, what `attempt.py` was supposed to do:

> attempt.py's heartbeat already wrote `<slot>_last_beat` for exactly this reason, and its own
> docstring says the stamp makes the age mean "how long since this run last did anything" - but
> nothing ever read it. **The fix was written and the reader was not updated.**

The reader *was* updated - `claim()` takes `newest = max(started, last_beat, doing_since)` at
`round.py:906` - and the **writer** was not: `attempt.py`'s `heartbeat()` wrote
`s["fixer_started"] = time.time()`. So the one line `round.py` documents as forbidden survived in the
tool that runs on every attempt, and it did both of the things the document says it does:

* **the window moved forward.** RUN.json read `started_ts` 05:43:01 for a claim at 05:30:15, so a run
  that worked 30 minutes reports 17 - the 98-minute understatement in
  `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, by the other road;
* **the beacon went silent.** `owned_slot()` compares the sandbox-local marker `claim()` wrote
  (stamp 1797658215.5) with `<slot>_started` in ROUND.json (1797658981.5). After the first attempt
  they no longer match, so `round.py --heartbeat` answered *"no fixer claim held by this sandbox -
  beacon written, slot untouched"* and returned before writing the beat. **Every fixer run this
  pipeline has had stops beaconing after its first attempt**, and a run whose beacon is silent is a
  run the next cron reads as dead.

It now writes `fixer_last_beat`. Verified in the same run: `attempt.heartbeat()` leaves
`fixer_started` identical before and after and moves `fixer_last_beat`, and `round.py --heartbeat`
then answers *"fixer claim refreshed - doing: ..."* and pushes `refs/heads/beacon-fixer` where it had
previously stood down. Commit `1d0d4eae4`.

---

## 9. THE CAUSE, measured to half a point: the text is in a 22.8 pt column where the page draws 96.8 pt

A second agent decomposed page 7 of the HEAD export against `word/document.xml` and the numbers
reconcile to **0.48–1.48 pt of cell inset, with nothing left over**. Every figure below is read from
`HEAD-041122.google.pdf` (rules from `get_drawings()`, spans from `get_text("dict")`) and from the
`.docx`'s own `word/document.xml`.

    row  w:trHeight   declared   real drawn   difference   cell3 block in the render
     19      583 tw     29.15 pt     52.00 pt     +22.85     51.12 pt   (8 lines + 7 lines + gap)
     20      820 tw     41.00 pt     73.00 pt     +32.00     72.52 pt
     21      820 tw     41.00 pt     58.00 pt     +17.00     56.52 pt
     22      816 tw     40.80 pt     57.00 pt     +16.20     56.52 pt

    page 7   all 22 rows: declared 559.60 pt, drawn 660.00 pt, difference +100.40 pt

and the row that spills the sheet, row 22, adds up exactly:

    content as declared                      34.80 pt
    content as drawn                         56.52 pt      +21.72
      of which  +15.00   ten line advances at 2.70 pt instead of the declared 1.20
                + 5.40   two paragraph gaps at 13.50 pt instead of the declared w:before 10.80
                + 1.32   the line box at 2.52 pt instead of 1.20
    w:trHeight floor 40.80 was 6.00 pt looser than the declared content, so
    real = 40.80 + 21.72 - 6.00 + 0.48 (cell inset) = 57.00 pt

**And the reason those paragraphs are eight lines long is the column they are in.** The page-7 table
is emitted with three columns — `w:tblGrid` **363 / 10636 / 456 twips** = 18.1 / **531.8** / **22.8 pt** —
and the cell that overflows is the **22.8 pt** one (x ≥ 572 in the render). The page draws that
material in a **96.8 pt** column (`FORM NO.60`'s fourth column, rules at 318.7 and 415.5). The same
text, in a column **4.2× narrower**, wraps into 6–8 lines where the page has 2 — and at 2.25 pt the
line box is 2.70 pt, so each of those lines costs 2.25× what the writer charged.

That is the whole refusal on this document, and it explains every arm that failed:

* **shaving `w:trHeight`** cannot help: the content is 21.72 pt *taller* than the declaration.
* **giving the runs a size** cannot help: the lines are already drawn at 2.25 pt and the pitch is
  already scaled with them.
* **scaling the whole grid to the page's band** cannot help: it keeps the wrong RATIO between the
  columns (531.8 : 22.8 instead of 175.7 : 96.8), so the narrow column stays narrow.

**The arm for the next run, stated exactly:** give a ruled table's columns the widths the page draws
for them, attributed by the row rules that cross them — on this document, column 2 from 531.8 pt to
175.7 pt and column 3 from 22.8 pt to 96.8 pt. It is the same defect `62_table_columns`
(source 23 / render 14) and `66_table_cell_width` (source 9 / render 3) have been reporting all along.
The measurement is two minutes with §7c's recipe plus the span read in §9; the risk is that a column
model change touches every ruled table in the corpus, so it must be measured on the full corpus and
on Google before it lands.

---

## 10. The column arm is real and it recovers 82 pt — and what is left is one 41.35 pt row

Built on the HEAD bytes, docx-level, measured in Google through `probe-docx.sh`. The page-7 table's
third column is the one that overflows, so it was given the width the page draws for it — column 3
from **456 tw (22.8 pt) to 1936 tw (96.8 pt)**, the difference taken out of column 2
(10636 → 9162 tw), so the table's total stays 573 pt:

    arm                                                   Google   page 7 last rule   tall rows
    HEAD                                                   11         684.5 pt         52 / 73 / 58 / 57
    col3 22.8 -> 96.8 pt                                   11         602.5 pt         49 / 48 / 42 / 42
    col3 + 100 tw off the 15 short rows                    11         815.5 pt         the 226.5 pt
                                                                                       Verification row
                                                                                       now fits page 7
    col3 + 160 tw off the 15 short rows                    11         815.5 pt         unchanged

**The mechanism is proved.** Widening that one column takes the four tall rows from 52/73/58/57 pt to
49/48/42/42 — **82 pt off the section** — and with a 5 pt shave on the fifteen short rows the
226.5 pt `Verification` row, which was the whole of page 8 in the HEAD render, now fits on page 7.

**What is left is a single row: 827 tw = 41.35 pt carrying the page number `7`.** Page 7 ends at
815.5 pt of an 820 pt body, so 4.5 pt remain and 41.35 does not fit. The second shave moved nothing
because the fifteen short rows are **content-bound at 13 pt** — below that they hold the 10 pt text of
column 2 at its 12 pt pitch, so their declarations no longer bind. There is no twip left to take above
it.

**So the next arm is that row, not the table.** A trailing row whose only content is the page number
is a page FOOT, and a page foot does not belong in the flow: emitted as a `w:tr` it costs 41.35 pt at
the bottom of a full page and pushes the spill. Two ways to take it, both to be measured on the full
corpus:

1. **put it in the section footer** (`w:footerReference` + a `w:p` in `footer1.xml`) so it occupies no
   flow height at all; or
2. **drop the row from the flow** where its whole content is the page number and the page has already
   been charged its bottom, which is the same trick `POST_TABLE_TW` already plays at 4 pt.

Either one takes `041122` and `Account_Opening_Form_Fillable_filled` to **10 pages** on this evidence.
It does not reach 9: the `Instruction` section (pages 9–10) still spills on its own 2,220 tw row, and
that is a second, separate arm.
