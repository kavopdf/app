# 28 DEC — `defect-group-big:field` attempts 9/10 and 10/10: the page-1 ascent box is refused by the page-1 top-gap guard, and the row closes at its limit

Fixer slot, 28 Dec 2026 (claimed 08:59 IST). Both arms built, measured, refused by
`regress.py --check` and reverted. The row is now 10 of 10 and SKIPPED by the limit; the gate
snapshot reads CLEAR.

## What attempt 8 left to measure

Attempt 8 (page-1 scope of the ascent box, `widgetBox() = LINE_MODE==0 && docWidgets>0 &&
curPageNo==1`) was refused only by `w:before-first-para 1 now, the mark has 0` — the first body
paragraph of page 1 carried a positive `w:before`. Its own finding named the one variant not yet
measured: keep HEAD's box on the first body paragraph.

## Attempt 9 — exclude the first body paragraph, forced exact

* `static int curPageNo` set beside `ctx.pageNo++`; `widgetBox()` as attempt 8.
* `static boolean pageFirstLine` captured at the two flow call sites just before
  `ctx.newPage = false` (DocxWriter.java:6465 / :7499). `ctx.newPage` is cleared BEFORE
  `spacing()` is called at :6541 / :7583, so a `!ctx.newPage` guard at the call site is always
  false — measured on the first build of this arm: the guard did nothing and the first paragraph
  still carried the box.
* the ascent branch in `spacing()` reads `widgetBox() && !pageFirstLine`; the `auto` argument at
  both flow call sites forced false for that one paragraph.

Engine built; corpus 244/244 converted; `word/document.xml` vs the store: **exactly 1 of 244
moved** (`Account_Opening_Form_Fillable_filled` 36c80830 -> 09cd1c32 -> 3cd0b28e on the final
variant), 243 byte-identical.

GOOGLE (release `p2w-fieldpage1b-28dec`, `gcheck.py --suffix fieldpage1b`, 1 of 1 scored, 0
refused): **24/47 -> 24/47**, no check gained, none lost; med_dy -38.7 -> -19.5 pt, page 1
worst_pt 335.84 -> 288.58, runs_matched 841 -> 844 — the same numbers attempt 8 measured, so
excluding the first body paragraph moves no Google check.

REFUSED: `w:before-first-para 1 now, the mark has 0` — the first body paragraph is now
`w:before="1178" w:line="1" w:lineRule="exact"` (HEAD writes `before="0" line="240" auto`), so
forcing it exact makes the guard worse. REVERTED.

## Attempt 10 — leave the first body paragraph on HEAD's own auto path

What attempt 9 proved wrong: forcing the first paragraph to the exact branch is what writes the
1178. So this arm keeps `widgetBox()` and gates ONLY the ascent branch
(`widgetBox() && !pageFirstLine`), and the `auto` argument is back to
`autoFlowLines() || ctx.autoPage || widgetBox()` as HEAD has it.

Engine built, the one document converted: the first body paragraph comes out
`w:before="1156" w:line="240" w:lineRule="auto"` — still a positive `w:before`, so
`google_safe.py` reports `w:before-first-para 1` against the mark 0 and `regress.py --check`
refuses it. The cause is not the box on that paragraph: the box shortens the page, the page
squeeze loop changes, and the first paragraph's `beforeTw` comes out 1156 where HEAD's squeezed
page leaves 22. No Google measurement was taken — the guard refuses the arm before any commit;
its Google result is the one measured on attempt 9's bytes (24/47, no check gained or lost).
REVERTED.

## Revert

`DocxWriter.java` and both store records restored from HEAD; engine rebuilt at
`2adf93eb9e144e04`; corpus reconverted 244/244; 244 `word/document.xml` hashes verified equal to
the store; `regress.py --check` PASS; txt gate untouched.

Row: `defect-group-big:field` **10/10 — SKIPPED**. `snapshot.py` now reads **CLEAR** (68 frozen,
0 open, 132 deferred) and `classpick.py` is open for Stage C (its suggestion: `04_chars_missing`).
