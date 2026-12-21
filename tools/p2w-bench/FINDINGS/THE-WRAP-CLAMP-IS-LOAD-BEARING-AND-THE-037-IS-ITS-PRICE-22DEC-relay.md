# The wrap clamp is load-bearing, and the +0.37 is its price

**Run:** relay, 22 Dec 2026. **Row:** `regression:041122-Account_Opening_Form`, attempt 5 of 5.
**Outcome:** reverted. The root cause is found and the fix is refuted, both by measurement.

## What the row said

    share5 98.65 -> 99.02 (+0.37); Google on this engine 26/47
    this document was better on 15 Nov - a commit since then made it worse

## What actually moved, and by how much

`benchmarks/RANKING.csv` has 105 committed revisions. Parsing this document's row out of every one
of them gives an unambiguous answer: `share5` is **98.65 in every revision from `9b5cfbdb5`
(2026-11-16) through `aa50d6120` (2026-12-15 15:30)**, and **99.02 in every revision from
`88337c44c` (2026-12-15 15:44) to HEAD**. Exactly one commit moved the number.

`88337c44c` — "engine: a cell's depth is its wrapped line count, not its paragraph count" — added
`clampWrapInset`, **HEAD `DocxWriter.java:11066`**, called at **`:10165`**. The commit message states
the regression itself and excuses it:

> The LibreOffice score of the two forms moved 98.65 -> 99.02 (worse), which DEBT-JUSTIFIED.json
> already authorises for this page-count class; they remain refused in Google, which is the renderer
> that matters, and are not clean.

**That excuse has expired.** `gverify.py --report` reads Google 0 refused of 243. This document is
page-count clean at 9 of 9 pages, 26/47, since 19 Dec. The ground the rise stood on no longer exists.

## The mechanism

`clampWrapInset` returns an in-cell `w:ind w:left` no larger than the one handed in. The indent is
how this writer states where a cell's text starts, so reducing it moves the cell's ink **left** —
and the reduction can be the whole indent. The call site's own comment names the case: a 9452 tw
indent in a 10636 tw cell is **472.6 pt** of leftward travel for every line in it.

`share@5px` counts ink landing more than 5 pt from where the page drew it. A 472 pt move is scored
as damage on every run of that cell. That is the +0.37, and it is the whole of it: with the clamp
disabled the score returns to **exactly** the pre-commit numbers.

But the clamp is also what makes the row fit. The same comment records the reason: the row is
`cantSplit` with `w:trHeight atLeast`, so it GROWS by `(lines - 1) * w:line` instead of splitting,
and the table that fitted its page stops fitting it — "9 pages in, 10 pages out, which the pipeline
refuses before it compares a line."

## The dose-response — the fix, built and refuted

Added `p2w.wrapcap` (twips) to `clampWrapInset`, capping the leftward travel: the returned indent is
`min(insetTw, max(spanTw - wantTw, insetTw - capTw))`. Built into `out/`. One LibreOffice render per
arm, `measure1.py` for the score.

| arm | share5 | median | LO pages (source 9) |
|---|---|---|---|
| HEAD (`wrapcap` unset) | **99.02** | 495.36 | **9** — admitted |
| `wrapcap=100` (5 pt) | 98.65 | 477.60 | 10 — **REFUSED** |
| `wrapcap=1000` (50 pt) | 98.65 | 477.60 | 10 — **REFUSED** |
| `wrapcap=2000` (100 pt) | 99.02 | 495.36 | 9 — admitted |
| `wrapcap=4000` (200 pt) | 99.02 | 495.36 | 9 — admitted |
| clamp off (`wrapgate=1e6`) | 98.65 | 477.60 | 10 — **REFUSED** |

**The page needs 100 pt of ink travel. `share@5px`'s tolerance is 5 pt.** There is no cap between
them: every cap that keeps the page has already moved the ink past the tolerance, and every cap
inside the tolerance loses the page. The two effects are one lever.

## What this means

1. **Reverting `88337c44c` is not available.** It trades 0.37 of score for a LibreOffice page-count
   refusal, which is strictly worse — a refused document is not compared at all.
2. **The row cannot be closed by any change to this lever.** It is closed by measurement, not by a
   patch: the +0.37 is the documented, measured price of the document being measurable at all.
3. **The `DEBT-JUSTIFIED.json` entry is now false in its premise.** It reads "Google renders this
   document at the wrong number of pages, so its LibreOffice score measures a rendering no reader
   opens". Google renders it at the right number of pages. The entry should not be deleted — nothing
   here is deleted — but it must not be read as a live excuse.
4. **A second, separate defect: the justification file has no ground condition.** All 151 entries in
   `DEBT-JUSTIFIED.json` are free text with no field naming a renderer or a page count, so nothing
   can notice when a justification expires. 50 of the 151 lean on a Google page-count refusal and
   **0 of 244 documents are refused today**. That is the finding to act on next, not this row.

## Refuted, do not repeat

- Capping the clamp's reduction at any value in 5 pt … 50 pt: loses the page (measured above).
- Disabling the clamp: loses the page (measured above).
- Reverting `88337c44c` wholesale: returns LO to 10 pages for a 9-page source (its own measurement,
  reproduced here).
- The 15 Nov score this row compares against is not a 15 Nov measurement. The baseline row holding
  98.65 was last written **2026-12-03** by `586327f1e`; the earliest committed baseline `0f55d9220`
  (2026-11-17) holds **86.18** for this document.
