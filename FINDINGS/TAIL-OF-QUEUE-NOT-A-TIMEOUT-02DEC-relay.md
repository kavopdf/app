# The ten documents that "the instrument declines to read" are not slow and not unrenderable - they are the tail of the queue

**02 Dec 2026, fixer slot 19:25 IST.** HEAD `35ed90e9`, engine `2d7332b40254490c` (fingerprint
`e0388ef4306576d8`), corpus 214 PDFs, 213 scored.

## What was believed

The run before this one (17:41) wrote, and this run's own prompt repeats as the next step:

> **The twelve unmeasured documents are not unrenderable. The instrument gives them 45 seconds and they
> need more.** ... `benchmarks/p2w.py`'s prerender waits `timeout=45` (its own comment says the 45 is
> deliberate) and `soffice_pdf` gives a document less than that again ... run by hand through
> `soffice --headless --convert-to pdf` with a fresh profile, `041122-Account_Opening_Form` produced its
> PDF in **1m54s of wall clock**. ... The next run should measure a document at a 240-second budget.

That reading says the missing set is missing because the render budget is too short, and the fix is a
timeout.

## What was measured

**1. The 45 s is the profile warm-up, not the conversion.** `benchmarks/p2w.py:522` is
`w.wait(timeout=45)` inside `_soffice_warm()` - a launch carrying no document. The conversion is
`soffice_pdf()`, whose default deadline is `time.time() + 280` (line 596), and `prerender()`'s isolated
retry gives a document `min(end, t_one + PER_DOC)` with **`PER_DOC = 90`** (line 102). No document is
given 45 s to render.

**2. The documents render in well under 90 s, through the instrument's own `soffice_pdf`, on this pod.**

| document | granted | ran | pages | PDF |
|:--|--:|--:|--:|:--|
| `041122-Account_Opening_Form` | 270.0 s | **64.4 s** | 10 | yes |
| `324_loan_amortisation_schedule` | 205.6 s | **21.6 s** | 7 | yes |

The 1m54s the previous run saw by hand included a cold LibreOffice profile; the instrument pays that
cost once per profile in the warm-up, which is not charged to any document (`CONV_EVIDENCE` starts
after it, by design - the 29 Nov probe that added it says why).

**3. `041122-Account_Opening_Form` measures to a complete result in 23.1 s.** It was the first of the
missing set this run scored; it is in the published table now at `share5 = 98.65`, which is the worst
row in the corpus - a real content-loss document, not an unmeasurable one.

**4. The missing set is the tail of a shortest-first queue, and that is the whole mechanism.**

`measure()` builds `todo` from every PDF that is not reusable, not failed and not exempt, then does
`todo.sort(key=_pages)` - shortest first, deliberately (a 300-page document at the head of a 290 s call
measures nothing). On a cold pod with an empty `DIST`, the eleven documents with no result sit at
**positions 202-211 of 212**:

    602_bookmarked_annual_report              202   (3 pages)
    landscape-page-inside-portrait-document   203   (3)
    table-across-page-break-repeated-header   204   (3)
    very-long-single-column-table             205   (3)
    gst-invoice-multipage-item-table          206   (4)
    412_page_labels_roman                     207   (5)
    bank-statement-5-pages                    208   (5)
    324_loan_amortisation_schedule            209   (7)
    Account_Opening_Form_Fillable_filled      210   (9)
    Prakashan_Print_Fidelity_Handbook         211   (10)
    416_many_tiny_pages                       exempt (300 pages, EXEMPT.json)

A 250 s slice measures about thirty documents from the front. Seven slices measured 203 and the run
ended 9 documents short of the tail, which is exactly the number the previous finding reported. **The
queue does reach them; the slot does not.**

## What is now true

* **No timeout change is needed.** `PER_DOC = 90` is three to four times what the slowest of these
  documents needs. A 240 s budget would buy nothing and would starve the batch, because
  `batch_end = end - min(PER_DOC, (end - now) * 0.5)` is already the half-budget branch for any call
  under 480 s - so raising `PER_DOC` changes no batch deadline at all.
* **The corpus closes in about five slices.** Starting from 205 of 213, five `score-slice.py --budget
  250` calls took it to **213 of 213, remaining 0** - the first complete measurement. `rank.py`
  published 213 rows, `STATE.json` reads `OK: no regressions against baseline`, `regress.py --stamp
  --only docx` stamped the docx leg to `e0388ef4306576d8`, `regress.py --check` PASSes, and
  `measure_gate.py` reads **`READY - every document measured`** (213/213, 0 blocking, 212 expected).
* **The cheapest way to close the tail is to finish it, not to instrument it.** The next run that has
  20 minutes should run `score-slice.py` until it says DONE before choosing a class - a complete table
  is what `--stamp` needs, and it costs less than the investigation it has been displacing.

## What would prove this wrong

* A document in the missing set that renders in more than 90 s on a warm profile, through
  `soffice_pdf` rather than by hand. (None of the two probed did.)
* A `score-slice.py` run that reports documents left after `measured 213/213`.

## One more thing this pass found, and it is an instrument defect

Re-earning the whole table on an engine that did not change moved exactly two rows:

| document | column | published | this pass |
|:--|:--|--:|--:|
| `15_stamp_on_scanned_page` | `text_recall` | 88.80 | **0.00** |
| `43_red_stamp_over_black_text` | `text_recall` | 94.17 | 94.19 |

The engine source is identical (`2d7332b40254490c` both sides), so the `.docx` bytes are identical and
the document did not change. A `text_recall` of 0.00 on a page whose `share5` is 0.03 - the ink is where
the original put it - cannot describe the same file. **`text_recall` is not reproducible across pods**,
and nothing in the gate reads it, so it can move without anything noticing. Recorded, not fixed: the
next run that touches `text_recall` should measure it twice on one pod first.
