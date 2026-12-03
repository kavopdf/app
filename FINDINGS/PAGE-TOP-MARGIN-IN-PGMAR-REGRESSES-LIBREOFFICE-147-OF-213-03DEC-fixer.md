# The page-top gap in `w:pgMar` is correct in Google and destroys 147 documents in LibreOffice

**Measured 03 Dec 2026, 07:19-08:10 IST, fixer slot. Verdict: REFUTED as a landing. Do not apply
`PATCHES/PAGE-TOP-MARGIN-03DEC.patch` to `app/` as it stands.**

## What was measured

The 06:01 run root-caused the page-top gap and measured it 1:1 in Google: Google Docs drops a
`w:before` at a page top after a hard break, so `416_many_tiny_pages` lost 87.25 pt of a 89.50 pt
gap on every page after the first, and `412_page_labels_roman` lost 61.0 of 61.35 pt. It built a
169-line patch that carries the gap in `w:pgMar` instead, measured it through the built engine, and
found both documents go **40/42 -> 42/42 in Google**. It did not land it because the engine
fingerprint moves and the LibreOffice table has to be re-measured first.

This run did that re-measurement. That is the whole point of the leg.

## The measurement

Patch applied to `DocxWriter.java` (plus one guard, below), engine rebuilt, corpus re-converted
(214 documents, engine `f65ff24c7f5549a3`), full score to completion:

    score-slice.py      213 of 213 measured, 5 slices, ~16 min
    rank.py             published 213 rows; ratchet vs the committed baseline
    regress.py --check  refused (STATE.json verdict REGRESSION)

| measure | value |
|:--|--:|
| documents compared to baseline | 213 |
| **worse by more than the 6.8 pt noise floor** | **122** |
| worse by any amount above 0.5 pt | 147 |
| improved by more than 0.5 pt | 2 |
| median delta, share@5px (positive = worse) | **+10.02** |
| worst | `41_coloured_headings_white_bg` 2.16 -> 96.30 |

The two "improvements" are `price-list-2col-dense-right-aligned` 27.89 -> 22.85 and
`390_wide_data_appendix` 3.23 -> 1.26. Two documents up, 147 down.

## Why

LibreOffice **honours** the page-top `w:before`. Google drops it. So in LibreOffice the gap was
already correct before the patch, and the patch adds it a second time: `w:pgMar w:top` pushes the
body down by the whole gap on every page of the section, while the flow above it was laid out with
`budgetTw` already reduced by the same amount. Every page shifts down by roughly the gap - which is
exactly the 90-plus point collapse on `41_coloured_headings_white_bg` and the other big movers.

The writer cannot branch on the renderer: the same bytes go to both. A construct that Google needs
and LibreOffice already has is not a construct the writer can emit for one and not the other.

## The guard that was added, and why it did not save it

`pageTopGapTw` read the page's topmost text line even when a table or a shape owned the page top, so
a page starting with a table measured the table's height as a "page-top gap" and pushed the whole
page down by it. The patch as shipped had no guard against that; this run added one (return 0 when
the first block is not a `Para`, and break once a `Table` is reached after the first text para).
It removes one failure path; it does not touch the double-count above, which is why 122 documents
still regress.

## What this changes for the next run

- The Google-side mechanism is real and still stands: Google drops the `w:before` at a page top.
  Do not re-derive it; the numbers are in `PATCHES/PAGE-TOP-MARGIN-03DEC.patch`'s javadoc and in the
  06:01 run's findings.
- **The repair cannot live in `w:pgMar`.** Any variant has to leave LibreOffice's render untouched,
  which means the gap must keep being emitted where LibreOffice reads it - or the change must be
  measured in Google only, and the LO leg accepted as blind, which `regress.py` will not accept
  while the table is what it is.
- A page-top defect that only Google shows is, by the gate's own design, a class the gate cannot
  keep. That is a finding about the gate, not about the writer: it belongs in
  `FINDINGS/`, not in `app/`.
- The patch stays in `PATCHES/` with this file beside it. It is measured evidence, not a candidate.

## Reproduce

    git apply PATCHES/PAGE-TOP-MARGIN-03DEC.patch     # + the Para/Table guard described above
    bash tools/p2w-bench/pod-prep.sh                  # rebuild + convert, ~5 min
    python3 tools/p2w-bench/score-slice.py            # repeat until DONE, ~16 min
    python3 tools/p2w-bench/rank.py                   # -> REGRESSION: 122 document(s) worse
