# 26 DEC — `defect-group-big:margin`, attempt 5/10: the sz<8 border-inset scoped to ONE-LINE cells is INERT in both renderers on all 77 documents it moves (0 gained, 0 lost). REVERTED.

**Run:** fixer, 26 Dec 05:20 IST slot · **Row:** `defect-group-big:margin`, frozen ·
**Outcome: reverted** · **Stage:** B — Google refused **0 of 244**, LibreOffice refused **0 of 244**;
snapshot **12 of 68 frozen rows still open**.

## Why this arm, and how it differs from attempt 4

Attempt 4 (25 Dec/26 Dec 00:14 slot) applied the `w:sz < 8` left-border inset with a
"wrap count at the narrower measure is not larger than at the wider one" guard: 80 of 244
`word/document.xml` moved, **Google +1 (`table-with-rotated-header` gained `47_margins`) and −1
(`table-with-merged-cells` lost `23_line_pitch`)** → reverted. The loss mechanism was recorded as
UNESTABLISHED.

Attempt 5 asks a narrower question: is there a scope in which a re-wrap is impossible **by
construction**? A cell whose text fits on ONE line at the measure it is written with cannot
re-wrap when the indent shrinks (the measure only grows). That is `fitsOneLine()`.

## The change (one file, `DocxWriter.java`)

* `table()`: `leftBorderTw` was `lbSz >= 8 ? lbSz*5/2 : 0`. Now `0`, then `lbSz >= 8` → unchanged;
  `0 < lbSz < 8 && fitsOneLine(cell, cellSz, spanTw, insetTw)` → `lbSz*5/2`.
* new `fitsOneLine(cell, cellSz, spanTw, insetTw)` beside `clampWrapInset`: word count (a single
  word never wraps → false), `measureTw = spanTw - insetTw`, `wrapLinesOf(cell, size, measureTw) == 1`.

Engine `afeb7b1b73846cc7` (built 7 s), corpus converted 244/244 (3.8 min).

## Measured — the changed set

`word/document.xml` sha256 against the HEAD store docxml: **77 of 244 moved**, 167 byte-identical.
(Attempt 4 moved 80 — the one-line predicate blocks 3.)

## Measured — Google (primary), all 77 changed documents

release `p2w-margin5-26dec` (77 .docx) ·
`gcheck.py --tag p2w-margin5-26dec --suffix m5-26dec` (77 of 77 scored, 0 refused-or-failed):

| | before | after |
|---|---:|---:|
| check-instances passing over the 77 | **3311** | **3311** |
| documents that gained a check | — | **0** |
| documents that lost a check | — | **0** |
| page-count refusals | 0 | 0 |
| clean (every check offered passed) | 28 of 244 | 28 of 244 |

## Measured — LibreOffice (secondary), the same 77

`benchmarks/gverify-lo/*.json`, all 77 re-measured on engine `afeb7b1b73846cc7`:
**0 gained, 0 lost**. 0 refused.

## What attempt 5 proves

* The one-line scope is **inert**: 77 documents changed bytes and not one check moved in either
  renderer.
* Being strictly narrower than attempt 4's guard, it also **blocks the one cell that gained**
  `47_margins` on `table-with-rotated-header` — that cell's text wraps (or is a single word), so
  the gain attempt 4 measured is not reachable from a single-line scope.
* Together with attempt 4 this closes the `sz < 8` border-inset lever in both of its forms:
  the wide guard costs a check on `table-with-merged-cells`, the narrow one buys nothing.
* **Do not re-spend**: the `sz < 8` border-inset (unguarded = attempt 2, wrap-count guard =
  attempt 4, one-line scope = this attempt). The row is now **6 of 10**.

## Reverted state

    git checkout HEAD -- DocxWriter.java benchmarks/gverify benchmarks/gverify-lo
    build-engine.sh -> engine 108b18688a15b3fc; corpus-convert --ensure -> 244 at 108b
    regress.py --check -> PASS; gverify.py --report -> 0 refused both gates, 28 Google clean, 75 LO clean

## Also measured this run (a probe, NOT an attempt)

`-Dp2w.nofootpart=1` (property only, no source change) moves **95 of 244** `word/document.xml`
and **0 of the 29 documents that fail `44_header_footer`** are among them. So the single-page
`footPart()` hoist is not the cause of that check's failures on any of the 29 — the 13 single-page
44-failers fail it together with `04_chars_missing`, i.e. the band line is absent from the export
for the chars-missing reason (a box the renderer rasterises), not because of the footer part.
Nothing was recorded against any row for this.

## Artifacts

    release   p2w-margin5-26dec (77 .docx)
    ledger    ATTEMPTS.json defect-group-big:margin attempt 6/10 (this attempt), reverted
