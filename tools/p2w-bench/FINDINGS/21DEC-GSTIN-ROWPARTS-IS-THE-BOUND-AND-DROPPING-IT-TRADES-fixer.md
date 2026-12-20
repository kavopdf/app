# `80_gstin_pan_cin_ifsc_table`: the bound is `rowParts <= 1`, and dropping it trades

**Date.** 2026-12-21
**Row.** `regression:80_gstin_pan_cin_ifsc_table`, attempt 5 of 5.
**Engine.** HEAD `52aee07e3fb0f26f`. Nothing was committed for the arm.

---

## 1. Which bound stops the arm, measured

The single-line-cell Google-box arm at `DocxWriter.java:10417` is guarded by
`ctx.autoPage && rowParts <= 1 && cellSz > 0f && cellBoxTw > 0 && vspan <= 1 && !cell.isEmpty()`.
Attempt 4 this run proved `ctx.autoPage` is not the blocker (the document's bytes do not move when
it is removed). This attempt instrumented **every** bound and converted the one document.

The writer makes two passes; the second (`autoPage=true`) is the one whose values reach
`word/document.xml`. Of 75 cells, 35 fail one bound:

```
30 cells  rowParts=1  fails=[]                       <- the arm fires
24 cells  rowParts=2  fails=['rowParts']
 1 cell   rowParts=3  fails=['rowParts']
10        empty cells (fail cellSz/empty as well)
```

A grown row, verbatim:

```
r=2 c=0 autoPage=true rowParts=2 wrapParts=2 nlParts=1 cellSz=7.0 cellBoxTw=140 cellBeforeTw=140
 vspan=1 empty=false rowLineTw=225 rowHeightTw=280 googleBoxTw=165
 FAIL(rowParts)=true FAIL(gBox>box)=false FAIL(gBox<=rowLine)=false FAIL(before+gBox>rowH)=false
```

So `googleBoxTw <= rowLineTw`, `cellBeforeTw + googleBoxTw > rowHeightTw` and `vspan <= 1` all hold
and the arm is reached. **`rowParts <= 1` is the only failing bound.**

`rowParts` counts **wrap** (`DocxWriter.java:9672`), not paragraphs: `nCps=0` for every cell, so the
`cps.size() >= 2` path never runs and these are one-paragraph cells that wrap to two lines. The
emitted XML agrees - `r=1` writes `w:before="92" w:line="165"` (the arm's output) while `r=0` writes
`w:before="213" w:line="107"` (pre-arm, blocked).

This also corrects the mechanism the 20 Dec diagnosis assumed: the rows grow because Google lays
**two** line boxes for a two-line cell, not because of a uniform 11.86 pt per row.

## 2. The change that reaches it, and its measured cost

Dropping `rowParts <= 1` fires the arm here: **share5 5.41 -> 3.00**, `word/document.xml`
`14f2a3b9 -> a6062367`. The narrower general form
`rowParts <= 1 || cellBeforeTw + cellBoxTw >= rowHeightTw` produces the identical bytes and score.
Scaling the box by the line count does not reach it (`2 * 165 = 330 > rowLineTw 225`; bytes
unchanged).

Reach, measured by converting all 244 documents with the variant and diffing `word/document.xml`
against the pipeline cache (228 comparable): **27 documents move.**

Both ways, on all 27:

| direction | document | delta |
|---|---|---|
| better | `80_gstin_pan_cin_ifsc_table` | **-2.41** |
| better | `03_stamp_vertical_90deg` | -2.16 |
| better | `374_org_chart` | -1.39 |
| better | `22_invoice_four_columns_txtpos` | -0.31 |
| better | `72_bank_statement` | -0.14 |
| better | `74_balance_sheet` | -0.11 |
| **worse** | `marksheet-subject-left-marks-right` | **+0.38** |
| **worse** | `360_restaurant_menu` | **+0.19** |
| **worse** | `gst-invoice-3line-items` | **+0.02** |
| **worse by class** | `75_merged_header_cell_three_columns` | share5 -0.24 but signature `displacement` -> **`mixed`**, a new failing class |

## 3. Why it cannot be landed, and what that rules out

Under OWNERSHIP §4d - no regression of any type, no trade, no debt - **this is not landable.** Four
documents get worse, one of them by joining a new failing class.

The clamp is not the cause: instrumentation shows `CLAMPED=false` on every fire, so
`before + LINE_BASE * box` is preserved and LibreOffice's baseline does not move. The harm is
structural: **Google lays N line boxes for an N-line cell while the arm moves only one.** Narrowing
to wrap-split cells only (`wrapParts == rowParts && cellBoxTw * rowParts ~ rowHeightTw`) changes
nothing on those four.

So the arm's remaining defect is not its scope but its **arithmetic**: it models a cell as one line
box, and the documents it must not touch are exactly the ones where the cell is N lines. The general
form that would work is one that declares **N x GOOGLE_LINE_EM** as the box and takes the whole
difference out of `w:before`, with the exact-shift condition (no clamp) so LibreOffice's baseline is
preserved. That is not measured here and is the next attempt's shape, not this run's claim.

## 4. What was not established

* **No `regress.py --check`.** Scoring the corpus is ~43 min. "No document worse" is measured on the
  27 documents the change moves, through `measure_doc`'s share5 and signature - **not** the 42-check
  Google set, and not a check-by-check LibreOffice diff.
* 16 of 244 documents have no cached pipeline `.docx` and were not comparable.
* The committed "~11.86 pt/row" figure was not verified; the trace explains the grown rows as
  two-line cells, which is a different quantity.

## 5. One line

`rowParts <= 1` - a wrap count, not a paragraph count - is the only bound keeping the arm off this
document; dropping it takes the row 5.41 -> 3.00 and worsens four other documents, one into a new
failing class, so it is recorded and not landed, and the arm's real defect is that it models an
N-line cell as one line box.

---

## 6. Addendum: the next shape is geometrically blocked (so the lever is not in this arm)

Attempt 5 named the next form as "declare **N x GOOGLE_LINE_EM** as the box and take the whole
difference out of `w:before`". Attempt 5's own instrumented trace shows that cannot work here:

| | box (tw) | `<= rowLineTw` (225) | `<= rowHeightTw` (280) |
|---|---:|---|---|
| N = 1 | 165 | yes | yes |
| N = 2 | **330** | **no** (over by 105) | **no** (over by 50 = 2.5 pt) |

The row is 280 tw; two Google line boxes need 330 tw. The arm's own bound
`googleBoxTw <= rowLineTw` - which exists precisely so the arm cannot lift `before + box` above the
declared `w:trHeight` and grow a row in LibreOffice - rejects the N-line box outright, and **there is
no room in the row to declare it even if that bound were relaxed.**

So the 50 tw gap **is** the growth, and it cannot be absorbed inside the cell. The fix for a
two-line cell needs the row's declared height (`w:trHeight`) to carry the second line box, which
moves page height and is therefore a **page-count decision (Stage A territory)**, not a cell-box
decision. That is why attempts 3, 4 and 5 - all of which swept cell-box and fill parameters - could
not close this row: **the lever is outside the arm they were sweeping.**

No code was changed for this addendum. It is recorded because it is the reason the next run should
not spend a fourth attempt on the same arm.
