# Row 1 of the pending list is a recorded trade, and four scans refuse the table

**Measured 20 Dec 2026, engine `52aee07e3fb0f26f` (git `cd513ec3e`), fixer relay slot 14:25-17:00 IST.
Two results, both verified against tools, neither of them a fix.**

---

## 1. `regression:table-across-page-break-repeated-header` is row 1 and it is a trade already written down

`pending.py` row 1 read:

    [regression] table-across-page-break-repeated-header
    share5 9.41 -> 32.40 (+22.99); Google on this engine 45/47, failing 18_displacement, 44_header_footer
    this document was better on 15 Nov - a commit since then made it worse

**The rise is real and it is not a bug in the writer. It is the `page-fit` post-pass**, and
`tools/p2w-bench/page-fit-restore-cost.json` already records this exact document, with both of its
numbers:

    pixel_with_fit      32.40        google_with_fit      45/47 (18_displacement, 44_header_footer)
    pixel_without_fit    0.54        google_without_fit   44/47 (+ 59_shape_anchor)

so undoing the fit buys **+31.86 share5** and costs **`59_shape_anchor` in Google**. OWNERSHIP 4d
refuses a worsening on either renderer in either direction, so the fit is kept and the trade is
written down rather than taken. `_how_to_leave` in that file names the only way out: repair
`59_shape_anchor` on the un-fitted bytes.

**Verified this run, three ways, because the two variants are easy to mistake for non-determinism:**

| bytes | how produced | share5 | Google |
|---|---|---:|---|
| raw engine output | `ConvertAll`, one document | **2.01** (`measure1.py`) | 44/47 (recorded) |
| + `page-fit` (what the corpus ships) | `corpus-convert.py`, the cache | **32.40** (full pass, `dist2/<doc>.json`) | **45/47** (`gverify.py --lo`, re-measured this run) |

The two `.docx` differ in exactly two constructs and in nothing else - **90 `w:trHeight` and 820
`w:spacing` attributes, all +8 twips**, text identical, `word/document.xml` `20c504340336277b` with
the fit and `d677f6a8d69a51bc` without. That is `page-fit.py`'s `row_diffuse` spreading one rule's
8 twips down the table: on 21-row pages the shortfall accumulates to the foot and every row below the
head is out of tolerance, which is precisely the `18_displacement` this document fails.

**So the row is not fixer work until `59_shape_anchor` is repaired on the un-fitted bytes.** Attempt 1
was recorded as `reverted` with that reasoning. It is not parked: it stays in the queue with 1 of 5
attempts spent.

**And `pending.py` should read `page-fit-restore-cost.json`.** It already reads `EXEMPT.json` and
`DEBT-SNAPSHOT.json` for the same purpose - a measurement that says "this rise is deliberate". A row
whose only remaining fix is forbidden by OWNERSHIP 4d is a row that spends five attempts proving what
a JSON file already says. That change was **not** made this run: it moves a row out of the work list,
and that decision deserves its own run with the numbers in front of it, not the last twenty minutes
of this one.

## 2. A complete scoring pass ran to DONE on this engine, and the gate refused the table - on four scans

This is the 20 Dec finding's "a complete pass cannot be persisted" reproduced with its cause.

    score-slice.py --status         scored 0/243            <- the store is outside the repo, pod was cold
    score-slice.py (six slices)     DONE - 243/243 scored
    rank.py                         published, STATE verdict "OK: no regressions against baseline"
    regress.py --check              REFUSED. This commit would land a regression.

The refusal is four documents, and it is not the one pending.py is worried about:

    hand-note-ruled-01      13.88 -> 14.23    +0.35
    scan-form-clean-05       1.06 -> 1.39     +0.33
    scan-form-shadow-06      0.84 -> 0.90     +0.06
    scan-tilted-08           0.17 -> 0.23     +0.06

Only **4 of 244** rows differ from the committed table at all, so the committed table was *not*
stale in general - this run's pass reproduces it. The four are image-only scans whose `.docx` carries
the OCR transcript, and the tree's engine carries `6179d975b` ("the scan's OCR transcript was drawn on
top of the scan - `w:vanish`, eight documents clean"). Its eight clean documents are real; these four
are what it moved the other way.

Checked one of them to the byte: `scan-tilted-08`'s raw engine output and the corpus's shipped `.docx`
**both measure 0.23**, and the committed table says 0.17. So the movement is in the `.docx` the engine
emits, not in the instrument and not in the post-passes.

**The table was reverted, not committed.** Publishing a table with four worse rows is the thing
`regress.py` exists to refuse, and OWNERSHIP 4d makes it a hard rule, not a ratchet to pay down.

## What would prove this wrong

* **On part 1:** build HEAD, convert this document twice - once through `corpus-convert.py` (fit kept)
  and once through `measure1.py` (raw) - and find the shipped bytes scoring better than 32.40, or the
  un-fitted bytes scoring better than 44/47 in Google. Either would move the trade and the row with it.
* **On part 2:** bisect `6179d975b` on the four scans. If the four are already at these numbers on its
  parent, then the rise predates it and the commit is innocent; the bisect is one build and one
  conversion each, `measure1.py` for the score.

## What this run did not do

No engine change, no `.docx` change, no instrument change, no check loosened, nothing deleted, no
entry removed from any exception table. `regress.py --check` is back to PASS on the tree as it was
found (`benchmarks/` reverted to HEAD after the refusal).
