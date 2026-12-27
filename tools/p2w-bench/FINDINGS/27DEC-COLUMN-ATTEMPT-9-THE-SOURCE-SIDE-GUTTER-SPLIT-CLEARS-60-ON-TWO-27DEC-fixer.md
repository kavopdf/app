# 27 DEC — `defect-group-big:column` attempt 9/10: the source-side gutter split — clears
# `60_text_column_right_edge` on 2 documents, 0 lost

**Run:** fixer, 27 Dec 17:0x IST slot · **Row:** `defect-group-big:column` (8/10 -> 9/10) ·
**Outcome: KEPT** · engine unchanged `dc5072e4a11656a6` (check-side change, no .docx byte moved) ·
`regress.py --check` PASS · txt gate PASS.

## The arm

`tools/p2w-bench/verify_google.py`, the check-60 line splitter `page_lines_tf(page, src)`:
the fixed `GUTTER = 2.0` pt was measured on the RENDER (62 Google exports: 5,603 of 5,843 gaps
under 0.5 pt, then 169 at 3-6 pt). The SOURCE is a different producer: the eq-* documents are
drawn word-per-span, so on eq-display-02 page 1 the line `The following relations` is 13 spans
with 3.61-3.62 pt gaps at a 10.91 pt size (0.332 em) and the 2.0 pt rule split every word into
its own box. Source-side lines now split at `max(GUTTER, 0.5 * span size)`; the render side is
unchanged at `GUTTER`. `src=True` is threaded from `columns(src[i], True)`,
`page_lines_t(src[i], True)`, `page_lines(src[i], True)` and `page_lines_tf(page_s, True)` inside
`_subst_explains`.

## Measured — both renderers, all 244 documents

* **All 244 Google records re-measured on the new check code** (gcheck, release
  `p2w-colsplit-27dec` — the tree's own `dc5072e4a11656a6` docx, assets verified against the store's
  `docxml` on 3 of 3 probed documents — suffix `colsplit27`, 244 of 244 scored, 0 refused).
  Compared by check NAME to the committed store:

    | document | Google before -> after | gained |
    |---|---:|---|
    | eq-display-02 | 35/42 -> **36/42** | 60_text_column_right_edge |
    | table-of-contents-dot-leaders | 45/47 -> **46/47** | 60_text_column_right_edge |

  0 documents lost a check, 0 documents newly failed anything (244 of 244 compared by check NAME).
* `60_text_column_right_edge` failures in Google: **41 -> 39** of 244.
* LibreOffice (the same gcheck pass re-rendered and re-scored every document): the same two
  documents gained 60 (eq-display-02 32/42 -> 33/42, table-of-contents-dot-leaders 38/42 -> 39/42),
  0 lost.
* Google clean **28 of 244** (unchanged — neither document is one check from clean), LibreOffice
  clean 75 of 244, refused 0 / 0.
* `regress.py --check` PASS (full corpus); txt gate PASS (244 documents, 0 worse).
* `gverify.py --report`: 244 of 244 Google and 244 of 244 LibreOffice records current against the
  engine in the tree, 0 stale by check code.

## What it does not do

`defect-group-big:column` is still open (9 of 10 attempts). No document becomes clean. The other
39 `60` failures are unchanged.

The arm is a RELAXATION of the source side (a source line can only get narrower, never wider), so a
document that passed 60 cannot newly fail from the split itself — but the merged box changes the
text key `render_columns` files a render line under, and the page line count that `COL_MIN_SHARE`
reads. A read-only sub-agent audit (check60-gutter-split-audit.md) measured the source-against-
itself control: 11 of the 24 documents with merged gaps fail 60 on the new code against 0 on the
old, two of them currently pass 60 in Google. The 244-document Google re-measure above is the
answer: 0 documents lost a check, so on the real render the change is a net gain of 2.

## What is left for attempt 10

The remaining 39 `60` failures are the buckets attempt 8's census named: the `over` leg (the
render really drawing past the source's column edge, e.g. eq-inline-01 measured a TRUE overrun),
the `hit-fallback: 0 (kg_n=0)` bucket (the widest source line's text key occurs nowhere in the
render column), `gcol < 3`, `med >= SUBST_RATIO`, `pairs < 3`. One untried arm is on record
(`coluB-01`: drop the ±10 pt y window in `_subst_explains` pairing, verify_google.py:3138); it was
NOT taken in this run.
