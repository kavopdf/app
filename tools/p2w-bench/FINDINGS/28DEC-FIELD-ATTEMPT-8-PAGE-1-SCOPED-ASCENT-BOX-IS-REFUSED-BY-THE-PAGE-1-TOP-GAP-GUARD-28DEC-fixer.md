# 28 DEC — `defect-group-big:field` attempt 8/10: the ascent box scoped to PAGE 1 ONLY — refused by the google-safe guard, no check gained

**Verdict: REVERTED. No Google check gained or lost, and `regress.py --check` refuses the construct
it writes (`w:before-first-para`).**

## The arm

Attempt 7 (same run, reverted) showed the ascent box on the 9-page form loses `25_invisible_text`
at document scope. Every VALUED widget of `Account_Opening_Form_Fillable_filled` is on page 1 —
9 `Text` + 5 `CheckBox` with a value; pages 2-9 carry 0 valued widgets out of 75/87/30/2/0/0/0/47 —
so this arm gave the box to page 1 only:

* new static `curPageNo`, assigned beside `ctx.pageNo++` (`DocxWriter.java:2626`);
* `widgetBox()` = `LINE_MODE == 0 && docWidgets > 0 && curPageNo == 1`;
* the ascent branch in `spacing()` and the two flow `spacing(...)` call sites read `widgetBox()`;
* `autoFlowLines()` untouched — the four gates stay as HEAD.

## The measurement

Engine `2e9c060fe01b9b3a`; corpus 244/244 converted; `word/document.xml` against the store:
**exactly 1 of 244 moved**, 243 byte-identical to HEAD.

| | HEAD | arm |
|---|---:|---:|
| Google `Account_Opening_Form_Fillable_filled` | 24/47 | 24/47 (no check gained, none lost) |
| Google `med_dy` | -38.7 pt | **-19.5 pt** |
| page 1 `worst_pt` | 335.84 | **288.58** |
| Google `runs_matched` | 841 | 844 |
| LibreOffice | 28/47 | 28/47 (same failing list) |

Google release `p2w-fieldpage1-28dec`, `gcheck.py --suffix fieldpage1`, 1 of 1 scored, 0 refused.

## What refutes it

`regress.py --check`:

```
Account_Opening_Form_Fillable_filled: w:before-first-para 1 now, the mark has 0 for this document
REFUSED. This commit would land a regression or an unmeasured engine.
```

The auto box's `w:before` lands on the FIRST body paragraph of page 1 — the page-1 top gap
`google_safe.py:102` lists as a construct Google drops (a page has no preceding break, so the gap
the page asked for is not rendered). The guard has no override, so the arm cannot land even though
it gains no check and loses none.

**Finding for the next attempt:** the page-1 scope has to exclude the first body paragraph (keep
HEAD's exact box there) if the box is to be tried on page 1 at all. That is the only variant of the
ascent box not yet measured on this document.

## Revert

`DocxWriter.java` and both store records restored from HEAD; engine rebuilt at
`2adf93eb9e144e04`; corpus reconverted 244/244; all 244 `word/document.xml` hashes verified equal to
the store; `regress.py --check` PASS.

Row: `defect-group-big:field` 8/10 attempts, 2 left.
