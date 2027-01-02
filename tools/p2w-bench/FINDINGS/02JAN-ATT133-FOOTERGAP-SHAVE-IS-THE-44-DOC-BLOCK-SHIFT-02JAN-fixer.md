# 18_displacement, attempt 133 (2 Jan): the FOOTERGAP shave is the missing block, and it is 3,280.7 pt across the 44

**Stage C. Refusals 0 / 0. Snapshot CLEAR. Google clean 48 of 244, LibreOffice 81 of 244.**
No engine change landed this run; this is a measurement attempt, and it is the first one that puts a
number on the largest term left in the class.

## 1. The render, not the model

Two documents were put through Google Docs on the tree's own `.docx` bytes
(`gone.py --tag p2w-att133-diag-02jan --suffix att133diag --no-collect`; the docx hash equals the
stored verdict's `docxml`, so the file measured IS the file Google rendered).

### 341_shipping_manifest (stored: med_dy 20.8, worst_dy 328.3, n_out 274 of 304, budget 16)

Measured on the export, source origin vs render origin, matched by text:

| what | source | Google | dy |
|---|---:|---:|---:|
| title | 14.00 | 15.53 | +1.53 |
| subtitle | 25.00 | 32.87 | +7.87 |
| table header row | 52.60 | 70.22 | **+17.62** |
| row 1 | 65.60 | 83.72 | +18.12 |
| row 24 (last) | 364.60 | 394.22 | +29.62 |
| `Total packages: 4,412 ...` | 565.28 | 421.83 | **-143.45** |
| `This manifest is generated ...` | 575.28 | 432.38 | -142.90 |

Three separate terms, in order of size:

* **the tail: the footer is 143.45 pt ABOVE its own baseline.** The page drew 200.7 pt of white
  space between the last table row and the foot; Google lays 27.6 pt.
* **the table: Google's row pitch is 13.5 pt against the source's 13.0** - +0.5 pt a row, 25 rows
  = +12.5 pt, the known ruled-row disagreement (trHeight 260 tw, insideH sz=3).
* **the head: +1.53 -> +17.62 over the three lines above the table.**

### annual-review-2col-uneven-columns (stored: med_dy -4.2, n_out 42 of 44, budget 3)

All 44 source runs match, and the whole document is displaced by **-4.17 pt, constant** (body lines
at 132.65/145.65/.../485.65 all read -4.17 to -4.19; the pitch is exact). The shift is created in
the four-line head block: source steps 5.84 / 4.16 / 32.00 / 14.00 against Google's
6.43 / 3.28 / 27.83 / 16.58. A single constant page shift, not a drift.

### Google's conversion is deterministic

341 was exported twice, in two separate Drive names (`att133diag`, `att133diagB`): the two PDFs
carry the identical baseline list, 29 rows, first 15.53, last 432.38. And the verdict re-collected
from the fresh export (`gverify.collect`) reproduces the stored numbers exactly - med_dy 20.8,
worst_dy 328.3, n_out 274, budget 16, runs_matched 304. **The store is reproducible; nothing in
this class is being steered by noise.**

## 2. Where the 143 pt goes: the FOOTERGAP shave

Instrumented `flowFromBox` (debug print only, `-Dp2w.debugGap`, reverted) and converted 341:

    GAP y=565.28 sz=7.0 afterTbl=-1.0 pitch=196.28 lastBase=369.0 flowY=369.0
        beforeTw=3918 lineTw=10

The engine computes the right gap: **3918 tw = 195.9 pt**, from the last row's edge at 369.0 to the
footer's box top. The emitted `word/document.xml` carries `w:before="317"`.

    317 = 3918 - 3450, and the same build prints
    FOOTERGAP grow=3450 gave=3450 auto=8305 budget=11904

So `shaveLastGap()` (DocxWriter.java:3660-3695, the `cellGrowTw >= FOOTER_SHAVE_MIN_TW` arm) gives
3450 tw of the footer's gap back to the page. The comment on that arm names its own four targets:
"320 (1814 of 3507 pinned, 52%), 341 (1300 of 3450, 38%), 360, 390" - it was built to clear a
**page-count refusal**, and the page count is now 0 refused on both renderers.

## 3. How far it reaches: 29 of the 44

`ConvertAll` over all 44 solo-`18_displacement` PDFs with `-Dp2w.debugFlow=1`, `FOOTERGAP` lines
attributed to their document by the summary line that follows them:

    documents with FOOTERGAP gave > 0 : 29 of 44
    total shaved                      : 65,613 tw = 3,280.7 pt
    median per document               : ~2,600 tw = 130 pt

largest: table-with-no-header-row 4264, balance-sheet-and-profit-loss 4000, mobile-bill 3904,
eway-bill 3794, electricity-bill 3700, payslip-label-left-amount-right 3706, salary-slip-corporate
3660, marksheet-subject-left-marks-right 3564, 320_balance_sheet_statutory 3507,
insurance-policy-schedule 3496, 341_shipping_manifest 3450.

For comparison, the whole exact-line family - the lever the class has been worked on for 20
attempts - totals **636.6 pt** across the same 44 (sub-agent, 2 Jan). **The FOOTERGAP shave is
five times its size and has never been counted.**

## 4. Why it is not a patch yet

Removing the shave is not free: it exists to keep the page count at the source's count. On 341 the
page fits without it in the model (`autoTw 11755 <= budget 11904`) and the Google render would put
the footer at 565.3 on a 595.3 pt sheet, so 1 page either way - but the same arm is what keeps
320, 360 and 390 at their page count, and a page-count refusal is a hard regression that
`regress.py --check` will refuse. The next attempt must be scoped: gate the shave on
`autoTw + cellGrowTw <= pageBudgetTw` (the page fits without it) and measure the 29 in Google for
page count first, then for `18_displacement`.

## 5. An instrument caveat found on the way

`gdisp.py` on the same export reports `matched 254 of 304, max 146.59 pt`. The check reports
`runs_matched 304, worst_dy 328.26`. The extra 50 pairs come from the split-span and inside-run
passes, and one of them lands a source run 328 pt from its render counterpart on a page where the
largest real displacement is 146.59. That does not change 341's verdict (146.59/2.17 = 67, still
over the tail clause), but `worst_here > 2.0` can be set by a mispairing alone, and the class's
`worst_dy` is the number every attempt has been steered by. Worth one measurement before the next
construct is judged on it.
