# THE POST-PASS COSTS THIS DOCUMENT 30 POINTS AND THE TABLE PUBLISHED THE BASELINE

**20 Dec 2026, fixer.** Found while landing the cell-slack arm; diagnosed read-only by two
sub-agents in the same slot. No code change in this file. It is the reason the regression gate read
a regression that did not exist, and it is a number that does not describe the thing it is printed
against - the disease `OWNERSHIP.md` is written about.

---

## 1. The two numbers, and they are both real

    python3 tools/p2w-bench/postpass.py <engine build>.docx
        postpass: carriers=0 baselines=0 fit=328tw 12990 bytes
    benchmarks/p2w.py measure_doc(source.pdf, engine build)              -> share5  2.01
    benchmarks/p2w.py measure_doc(source.pdf, the same build, post-passed) -> share5 32.40

`corpus-convert.py` writes the **post-passed** `.docx`. So 32.40 is the page the pipeline ships and
2.01 is a page it does not ship. The published table said 2.01 until this run republished it.

**Careful, because two different 2.01s exist and one of them is not a measurement at all:**
`benchmarks/CENSUS.csv:148` carries `share5 2.01, max_pt 12.0, pages 3` as the **15 Nov baseline**.
`benchmarks/RANKING-BASELINE.csv` is the table the debt ratchet compares against. So the gate's
"2.01 -> 32.40" is a comparison against a five-week-old level, not against yesterday's build - and
the 32.40 is not new this run either: a HEAD build (this run's change stashed), post-passed,
measures 32.40 with `max_pt` 10.08, identical.

## 2. What the pass does, in the code

* `postpass.py:65-69` loads `corpus-convert.py` and runs its three post-passes; the printed `fit=` is
  the third one only, `corpus-convert.py::_page_fit` (`:497`) forwarding `fit_docx()`'s third value
  (`:595`), i.e. `page-fit.py:392-428`.
* `page_fit` (`page-fit.py:405-427`): per page segment, up to 6 passes, `need = segment height -
  sheet budget` (A4 less `FOOT_TW 988`), tables sorted by row count, each shaved by `shave_table`.
* `shave_table` (`page-fit.py:337-362`): per row, `slack = w:trHeight - legacy content charge`,
  `cut = need*slack/total`, a proportional cut of **`w:trPr/w:trHeight/@w:val`**, never more than the
  row's slack. Each shaved row then calls `shrink_cell` (`:265-291`), which takes the same delta out
  of the cell paragraphs' **`w:spacing/@w:before`** first, then **`@w:line`**.
* Guards: `w:line` never below 20 tw; a row never cut below its content; `fit_docx` returns zeros
  unless the document has an explicit page break AND an over-budget segment (`:468-481`); and
  `corpus-convert.py:594-599` **restores the writer's bytes** when the fitted file scores worse
  (`:630-657`) - except for a document listed in `page-fit-restore-cost.json`.

**This document is that file's only entry**, which is why its 328 tw survives while every other
document the pass would have cost is restored. `page-fit-restore-cost.json` records the pair
itself: `pixel_with_fit 32.4`, `pixel_without_fit 0.54`, `pixel_cost_of_fit 31.86`,
`google_with_fit "45/47"`, `google_without_fit "44/47"`.

## 3. Why 328 tw is 30 points

328 tw = 16.4 pt = **34 px at 150 dpi**; the `share5` tolerance is 5 px = 2.4 pt. `position()`
(`benchmarks/p2w.py:1136-1146`) measures, for every source-ink pixel, the distance to the nearest
produced-ink pixel, and share5 is the percentage beyond 5 px. The pass only ever **shrinks**, so
nothing is pushed off the sheet and the page count does not move (3/3, `GOOGLE-PAGES-19DEC-PC33.json`
and the gated-bytes table in the 19 Dec finding). It is pure vertical displacement: 45 rows shortened
by a cumulative 16.4 pt lifts everything below each cut row, and on a page that is mostly one table
~30 % of the ink lands more than 2.4 pt from where the source drew it.

The 19 Dec bisect separates it exactly:

    page_fit alone     0.54 -> 29.77
    row_diffuse alone  0.54 -> 32.40
    shipped            32.40

so **~29.8 of the 31.9 points is the 328 tw shave**, and the rest is `row_diffuse`, which the shave
does not undo.

## 4. How far this reaches

The **pass** touches **5 of 244** documents (`corpus-convert.py:515`: "Measured: 5 of 244 documents
change bytes"; the five are named in
`FINDINGS/19DEC-PAGE-FIT-IS-GATED-ON-ITS-OWN-MEASUREMENT-19DEC-relay.md:69-73`:
`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`, `very-long-single-column-table`,
`table-across-page-break-repeated-header`, `one-page-rotated-180-degrees`).

The count for the **shave alone** (`fit > 0`) is **not derivable from committed records**: no file
carries per-document shaved twips, and `postpass.py --json` would write them but no such JSON is
committed. `page-fit.py`'s own comments disagree with each other and with the measurement
(`:436-440` says 136/244 unconditionally and then 10 documents; `:469-475` says 9 and 4;
`corpus-convert.py:515` says 5, and only the 5 is measured through the shipped path).

## 5. Which tool to trust

* **Trust `benchmarks/p2w.py measure_doc` on the post-passed `.docx`** - that is what `RANKING.csv`
  is written from, and it is what the user's page is.
* **Do not trust `measure1.py`** for an absolute level: it converts with `ConvertAll`
  (`measure1.py:51`) and never runs `postpass.py`. It scores a document the pipeline does not ship.
  `probe-docx.sh` was fixed and does run the post-pass before scoring (`:147-155`), so it agrees.
* A fixer who measures with `measure1.py` and compares to `RANKING.csv` is comparing two documents.

## 6. What a next run should do

1. **Decide the one document on its merits.** `page-fit-restore-cost.json` says the fit costs 31.86
   points of pixel match and buys 1 check in Google (45/47 with the fit, 44/47 without). That trade
   was made before this rule existed. It is now a one-document decision with both numbers in hand.
2. **Make the pass publish its own per-document shave** (`postpass.py --json` exists; nothing calls
   it in the corpus path). Until then "how many documents does the fit cost" cannot be answered, and
   the three comments in `page-fit.py` will keep disagreeing.
3. **Never quote 2.01 as this document's level.** It is the 15 Nov baseline. The shipped bytes are
   32.40, and that is the number the frozen level now holds.
