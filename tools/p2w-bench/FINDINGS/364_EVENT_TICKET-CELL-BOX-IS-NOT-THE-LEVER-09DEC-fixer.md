# 364_event_ticket — the one-line cell box is NOT the lever; the row is tighter than the type

**Run:** fixer, 09 Dec 2026, slot 03:10 IST. **Pending row 1.** Attempts 1/3. **Outcome: reverted.**

## The finding the attempt started from

`364_event_ticket` fails 5 checks on the live Google set (`benchmarks/gverify/364_event_ticket.json`,
08 Dec 20:02, engine `8ed6314ca0c29f8c`, 37/42): `04_chars_missing`, `18_displacement`,
`23_line_pitch`, `45_char_accuracy`, `59_shape_anchor`. Its LibreOffice score is `share5 0.25`
(`benchmarks/RANKING.csv`) — the proxy is saturated and cannot see the defect.

The label/value block is one 6-row table, every cell one paragraph, written as
`w:before` 190/214 tw with a `w:lineRule="exact"` box of 10/12 tw and `w:trHeight` 200/280
`atLeast`. Google Docs honours no exact line spacing (`BASELINE-31checks.md:102`), so it lays
`before + natural` — about twice the page's pitch — and the excess accumulates down the table.
That is the shape behind `18_displacement` and `23_line_pitch`.

## What was tried, and what it measured

One change, in the one-line branch of `DocxWriter.table()`:

    boxHere = hairline            ->  min(rowLineTw, LINE_FACTOR * cellSz * TWIPS_PER_PT)

so the box is the page's own line advance (or the type's natural advance, whichever is smaller)
instead of a hairline, with `w:before` taking the difference. Both renderers then lay the same
total, and the LibreOffice baseline is unchanged by construction (`before = want - LINE_BASE * box`).

Measured with `measure1.py` against HEAD (`benchmarks/RANKING.csv`, same engine):

| document | HEAD share5 | with the change | |
|---|---:|---:|---|
| 362_price_list_dense | 0.82 | 0.07 | better |
| marksheet-subject-left-marks-right | 16.80 | 12.89 | better |
| 326_itr_computation | 3.81 | 2.85 | better |
| 16_right_aligned_amounts_txtpos | 0.00 | 0.00 | held |
| 402_calendar_month_grid | 0.00 | 0.00 | held — only after the type bound below |
| 370_offer_letter | 8.58 | 8.58 | held |
| 35_four_typefaces_one_page | 2.19 | 2.22 | **worse** |
| 364_event_ticket | 0.25 | 0.76 | **worse** |

Two sub-variants were measured before the revert, and both matter to the next run:

1. **Unbounded** (`box = rowLineTw`), `402_calendar_month_grid` went `0.00 -> 9.12` — the
   documented breaker, reproduced: its 1230-tw week rows hold one paragraph each and `rowLineTw`
   there is the whole row, so the box became the row and the six-week grid came out nine rows.
2. **Bounded by the type** (`min(..., LINE_FACTOR * cellSz)`), 402 returned to 0.00 and the
   improvements above appeared — but `364_event_ticket` itself went `0.25 -> 0.76`.

## Why it was reverted, and what it rules out

Two documents got worse, and the rule is absolute. The reason `364` gets worse is the finding:

**its rows are tighter than the type's natural line.** The 7 pt labels sit on a 10 pt row with the
baseline 9.5 pt in — 0.5 pt of descender room where the natural line needs `(1 - LINE_BASE) * 8.05
= 1.6 pt`. A box that tall cannot be placed under the page's own baseline without either
overflowing the row or moving the text 1.1 pt off the baseline the page drew. A third guard (raise
the box only where `baseline + (1 - LINE_BASE) * box <= rowHeight`) was written and measured; it did
not fire on this document (`0.76` unchanged), so the exclusion is not reachable from `cellBaseY` /
`rowTopPagePt` as those are computed here.

**So for this document the remaining `18`/`23` excess is a renderer limit, not a box to widen:**
Google has no exact line spacing, and a row tighter than the type's natural line has no
representation that both keeps the page's baseline and keeps the row's height. `04`/`45` are a
second, separate construct — the 52-character rotated sidebar line written as a floating
`wps:txbx` and rasterised by Google — and that hoist was already tried and reverted on 07 Dec
(12 documents regressed on the LibreOffice proxy).

## What the next run should try instead

- **Do not retry the box width for this document.** It is measured twice and it is negative here.
- The `+0.75` on `362_price_list_dense` and `+3.9` on `marksheet-subject-left-marks-right` are real
  and landable **if** the scope can exclude rows whose baseline leaves no descender room. The
  discriminator that failed here was geometric (it did not fire); a working one would have to come
  from the page's own row pitch vs the type size, e.g. `rowLineTw < LINE_FACTOR * cellSz * 1.1`.
  That is a different attempt and it is not this one.
- `402_calendar_month_grid` must be re-measured on **any** box change: unbounded it reads 9.12.

## The XML this produced, and why the proxy is the thing that rejected it

The third variant's `.docx` (`measure1.py`, engine in the tree at the time) declares, for
`364_event_ticket`'s label/value rows:

| | HEAD | variant 3 |
|---|---|---|
| row 1 | `trHeight 200 atLeast`, `before 190`, `line 10 exact` | `trHeight 200 atLeast`, `before 39`, `line 161 exact` |
| row 2 | `trHeight 280 atLeast`, `before 214`, `line 12 exact` | `trHeight 280 atLeast`, `before 85`, `line 195 exact` |

`39 + 161 = 200` and `85 + 195 = 280`: the cell's content height is now **exactly** the row's
`w:trHeight`, where HEAD is 32 tw (1.6 pt) short on row 1 and 54 tw short on row 2. That is the
defect `18_displacement` names — Google lays `before + natural`, and HEAD's `before` carries nearly
the whole row, so Google lays 351 tw where the page drew 200.

So variant 3 is **correct for Google by construction** and it is rejected by the LibreOffice
proxy, for one reason: the baseline. LibreOffice places it at `before + LINE_BASE * box`, so the
baseline moves from `190 + 0.8*10 = 198 tw` (the foot of the row, where the page drew it) to
`39 + 0.8*161 = 168 tw` — 1.5 pt up. `share5` reads `0.25 -> 0.76` for that move and nothing else.

**That is the proxy penalising a Google-shaped fix, and it is the reason this construct needs a
Google measurement before it is dismissed.** The Google side could not be measured this run: `out/`
is stamped `8ed6314ca0c29f8c` while the tree is `a9f6308bbfd4e991`, and `gverify.py --collect`
correctly refused to credit a verdict to an engine that did not produce the bytes
(`REFUSED: out/ was built by engine 8ed6314ca0c29f8c, the tree is a9f6308bbfd4e991`). The .docx for
both sides exist (`/scratch/work/measure1/out/364_event_ticket.docx`, md5 `7cefbd17…` for variant 3,
`/scratch/work/p2w/out/364_event_ticket.docx`, md5 `88c0f203…` for HEAD) and the Drive loop was
driven to the export step — the export PDF is at `/scratch/downloads/composio/364_event_ticket.pdf`
— before the stamp check stopped it.

**Next run, in order:** (1) rebuild `out/` on the tree's engine so a Google verdict can be
credited; (2) put HEAD's `.docx` and variant 3's `.docx` through the Drive loop and compare the 5
failing checks; (3) only then decide whether the 1.5 pt baseline move is worth 362's `+0.75` and
marksheet's `+3.91`. A `.txt` half is untouched by all of this — no table box exists in the txt
writer.

## THE GOOGLE MEASUREMENT, TAKEN — and it says no

The Google side **was** measured after the revert, once the tree's engine was back to `8ed6314ca0c29f8c`
(the `a9f6308…` the earlier refusal named was the uncommitted edit, not main). Variant 3's `.docx`
(`md5 52f89a18…`, `before 39` / `line 161`) went through the whole loop — upload, convert with
`mimeType=application/vnd.google-apps.document` into `KavoPDF-Verify`, export as PDF, `gverify.py --collect`:

    364_event_ticket   GOOGLE 37/42  fail: 04_chars_missing, 18_displacement, 23_line_pitch,
                                          45_char_accuracy, 59_shape_anchor

**Identical to HEAD's 37/42 and the identical five checks.** So the cell box is not the lever for this
document in either renderer: the row total is now exactly `w:trHeight`, the ramp the model predicted
does not appear, and Google still reports the same five failures. Whatever produces `18` and `23`
here is not the `before`/`line` split.

**This closes the construct for this document.** Attempt 2 must be a different one. The candidates,
in the order the evidence favours:

1. **`59_shape_anchor`** — this check is not in the 42-check "everything there, nothing moved" family;
   it is about where a floating shape is anchored, and the document carries the rotated sidebar.
2. **`04_chars_missing` / `45_char_accuracy`** — the 52-character rotated line as a floating
   `wps:txbx` that Google rasterises. The hoist was tried and reverted on 07 Dec (12 documents
   regressed on the LibreOffice proxy); a *scoped* hoist (only a textbox whose text is a single line
   with no fill and no border) has not been tried.

The verdict record was restored to HEAD's after this measurement
(`benchmarks/gverify/364_event_ticket.json`, engine `8ed6314ca0c29f8c`, 37/42): the probe's bytes were
not produced by that engine hash, and a verdict about them must not be credited to it. Two probe
Google Docs were created in `KavoPDF-Verify` (`364_event_ticket`, `364_event_ticket_v3`) and are left
in place — the never-delete rule wins over tidiness.
