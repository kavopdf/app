# 59_landscape_mixed_portrait: the displacement is a compounding row rung, not a placement error

20 Dec 2026, relay run, stage B (both refusals 0, pending 192, row 1).

## What was measured before anything was changed

Row 1 of `pending.py` is `regression:59_landscape_mixed_portrait`, share5 0.00 -> 14.67.
Fresh verdicts on the tree engine `76ea28c21e01ef34`:

    LibreOffice 41/42, failing 18_displacement only
    Google      40/42, failing 18_displacement and 59_shape_anchor
    01_page_count PASS on both (2 pages, source 2)

The stored detail says 8 runs out on page 2, worst 4.48 pt against a 3.02 pt tolerance.

## The mechanism, measured off the two PDFs rather than reasoned about

Source and a LibreOffice render of the built `.docx` were opened with PyMuPDF and matched run by
run on page 2. The first ink on the page is within 1.20 pt, so this is **not** a placement error at
the top of the sheet. The table rows then drift, at a constant 0.5 pt per row:

    row   y      dy
    1    82.48  +0.82
    2   100.48  +0.22
    3   118.48  -0.28
    4   136.48  -0.78
    5   154.48  -1.28
    ...        -4.48 at row 9

Source row pitch is 18.00 pt, the render's is 17.50 pt. 0.5 pt is exactly
`ROW_RUNG_UNDER_TW` = 10 twips, applied to every row of a UNIFORM grid. The shortfall compounds,
and it is the sum - not any one row - that 18_displacement measures.

The page has the paper for it: last ink at 561.00 of 595.30 in the source (34.27 pt slack) and
557.40 in the render (37.90 pt slack). The render is 3.6 pt SHORTER than the source on a page with
34 pt of slack, so the height is there to give back.

## The attempt that was built, measured and reverted

`ROW_RUNG_GRID_BUDGET_TW = 50`: on a uniform grid the rung may spend 50 twips in total (five rows)
instead of `ROW_RUNG_MAX_ROWS` = ten rows. A row count cannot bound a sum; 2.5 pt is under the
3.02 pt tolerance at 9.5 pt text.

    before: worst drift -4.48 pt   (18_displacement FAIL)
    after : worst drift -3.60 pt   (18_displacement FAIL)
    moved : 23 of 244 documents
    gate  : REFUSED - unmeasured engine (correct; the changed set was never re-rendered in Google)

Reverted: it is the right direction and still 0.58 pt outside tolerance, so the row does not close,
and a change that moves 23 documents cannot be re-measured on the Google leg inside one slot.

## What the next run should know

Rows 1 and 2 are UNCHANGED under the cap (+0.82, +0.22), so the rung accounts for about 2.7 pt of
the 4.48 and roughly 1.8 pt comes from somewhere else in the same table. Find that second
contribution before re-tuning the budget. Do not set the budget to 40 to fit this one document:
that is a rule for one document, and OWNERSHIP 5 forbids it.

## A second defect found while doing this, which is a pipeline defect and not this document's

`corpus-convert.py --ensure` rebuilt the SAME engine (`76ea28c21e01ef34`) twice on this pod and the
two builds did not agree: 9 of 244 `.docx` came out with different bytes, `corpus-changed.py`
pruned their verdicts as stale, and `gverify.py --report` fell from `244 verified` to
`236 verified` with no engine change at all. That is the exact disease OWNERSHIP 4b describes -
a store that reads blind - caused by a build that is not byte-reproducible on a fresh pod.
It is not fixed here. The next run that sees a clean-count fall should check this before it calls
the fall a regression (4e), and `grestamp.py --prove OLD NEW` needs the OLD directory, which a
`--ensure` rebuild overwrites: a run must copy `/scratch/work/p2w/out` aside BEFORE it rebuilds.
