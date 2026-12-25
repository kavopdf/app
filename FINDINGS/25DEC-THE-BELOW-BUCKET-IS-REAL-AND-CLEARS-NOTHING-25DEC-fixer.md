# The declaration inside the 12.75 pt bucket is real, and it clears nothing

**25 Dec 2026 · fixer slot 21:0x IST · Stage B · `defect-group-big:table` attempt 4 of 10 · engine
`e2deda606b488a3e` (arm) / `7fb1aed7c14ceb26` (arm + prop) · REFUTED, reverted.**

Google refused **0 of 244**, LibreOffice refused **0 of 244**; the snapshot holds 13 frozen rows open,
so Stage B is the work. `pending.py` order puts `defect-group-big:table` first.

## The question this attempt answers

`FINDINGS/row-pitch-constructs-23DEC-WHAT-CAN-LOWER-THE-LAID-ROW-HEIGHT-23DEC-subagent.md` §0.2 named
one gap: **the 12.75 pt bucket has never been requested.** Every declaration this writer has emitted on
a pitch-bound grid - 260, 250, 262 - rounds to the same laid height, `laidTw = 270 = 13.5 pt`. The
23 Dec dither was built to ask for the bucket below and emitted **262 on every row** instead: its
`dBelow = 247` sat under `rowLineTw = 252` and its own gate refused it. So "Google cannot lay a row
lower" was inferred from a content-floor story the staircase alone also explains.

## The arm

`DocxWriter`, property-gated `-Dp2w.belowBucket=1` (default OFF; the HEAD build is byte-identical):

* `declForLaidTw(B) = 15 * (B/15 - 1) + 7` - the largest declaration whose laid height is exactly
  `B` (the inverse of `laidTw`). For a page pitch of 260 tw: **247 lays 255 (12.75 pt)**, **262 lays
  270 (13.5 pt)**.
* On a uniform `w:trHeight` grid the existing rung refuses - `rungGridRows && keepRows > 10 &&
  pitchBinds && rowCapTw <= 0 && squeeze == 1 && !recut && rowParts == 1` - and where
  `laidTw(rowHeightTw) > pitchTwHere` (Google lays the row one bucket too tall), each row takes the
  bucket BELOW or ABOVE the page's pitch, whichever keeps the running **laid** sum nearer the page's
  own running pitch.

Built (7 s), corpus converted 244/244 with the prop (engine `7fb1aed7c14ceb26`), **18 of 244**
`word/document.xml` moved. `341_shipping_manifest` now declares **17 rows at 247 and 8 at 262**
(laid 255 / 270; sum 6495 tw against 25 × 260 = 6500) - the pattern the 23 Dec dither never reached.

## Measured in Google, before and after (release `p2w-belowbucket-25dec`, `gcheck --suffix bb25`, 18 of 18 scored)

| | HEAD | arm |
|---|---:|---:|
| Google clean (whole corpus) | 28 | **28** |
| documents that gained a check | - | **0** |
| documents that LOST a check | - | **3** |
| failing check-instances on the 18 | 66 | **69** |
| Google page-count refusals | 0 | 0 |

The three losses: `320_balance_sheet_statutory` (`25_invisible_text`),
`390_wide_data_appendix` (`59_shape_anchor`),
`bus-timetable-station-left-times-right` (`46_text_crossing_rule`).

## What it proved - the bucket is REAL

The laid pitch moved, which is the measurement the 23 Dec file asked for:

| document | med_dy HEAD | med_dy arm | n_out HEAD | n_out arm |
|---|---:|---:|---:|---:|
| `341_shipping_manifest` | 20.8 | **17.3** | 274 | 303 |
| `06_rect_paid_stamp_red_transparent` | 7.0 | **1.7** | 90 | 53 |
| `351_omr_answer_sheet` | 7.6 | **2.6** | 65 | 41 |
| `320_balance_sheet_statutory` | 18.3 | **11.3** | 72 | 72 |
| `price-list-right-aligned-amounts` | 10.3 | **7.8** | 123 | 148 |
| `balance-sheet-two-columns-of-figures` | 13.0 | **10.4** | 90 | 90 |

So **Google honours a 247 tw `w:trHeight` at 12.75 pt**: the staircase is real, the below bucket is
reachable, and the content-floor story is dead. What is refuted is the **alternation as a fix**: a
2:1 mix of 12.75 and 13.5 pt is arithmetically exact for the *foot* of a table but leaves the
per-row displacement inside `18_displacement`'s budget on none of the 18 documents, and three
documents lose one check each (a shorter row pulls a rule through text, or moves a shape's anchor).

Reverted: source restored, engine rebuilt at HEAD `108b18688a15b3fc`, corpus reconverted, and all 18
re-measured at HEAD (release `p2w-belowbucket-25dec-head`, suffix `bb25head`). Store after:
244 verified, **28 clean in Google, 75 in LibreOffice, 0 refused**; `regress.py --check` PASS.

## What the next run should not repeat

* Do not re-ask for the below bucket to see whether it exists - it does (this file).
* Do not rebuild the dither (attempt 4 here; 23 Dec: 262 on every row, 28 → 28, one check lost).
* `w:hRule="exact"` on these rows: 19 Dec arm C, 12 pages unchanged - Google ignores it, LO clips.
* `tblBorders -> nil`: 01 Dec probe C, span 298.25, med -7.72, `59_shape_anchor` 302 -> 50.

## Sub-agents (two, both read-only, both answered)

* `defeT-25` - which construct comes next on this row after attempt 4: **the `w:sz` rule-width
  probe** (`tblBorders` sz=1 / sz=6 against 341's sz=3, `w:trHeight` untouched at 260, one Google
  render each). Note the contradiction it found: `DocxWriter.java:9510` asserts a trHeight-driven row
  is 13.0 pt either way, which is inconsistent with `laidTw(260) = 270`. The sz probe is the
  discriminator, and `szOf` clamps to `TABLE_RULE_SZ_MIN = 2`, so sz=1 is not emittable without
  touching the clamp.
* `gateC-25` - which frozen rows can close by proof: **none can**. `skip.py` has only two exits
  (limit reached, or a zero-limit kind); OWNERSHIP 4q gives no third. One row, `defect-group-big:field`
  (2/10), is declared NOT LANDABLE by its own 24 Dec finding ("the group owns no Google check"), so
  its remaining 8 attempts must be spent honestly - the first measurement it names is whether
  `TXT-P3-JUSTIFIED` clears `23_line_pitch` on `journal-2col-with-footnotes`.

## What this also proves about `341_shipping_manifest` - the residual is NOT row pitch

The greedy alternation keeps the running laid sum within **5 tw = 0.25 pt** of the page's own pitch
at every row (255, 270, 255, ... against 260 each). `18_displacement`'s tolerance at 6.2 pt text is
`clamp(0.35*6.2, 1.5, 4.5) = 2.17 pt`. So if 341's failure were the row pitch, the arm would have
cleared it. It did not: `med_dy` fell only 20.8 -> 17.3 and `n_out` ROSE 274 -> 303.

So 341's `18_displacement` is dominated by something that is not the per-row pitch - a rigid step at
the table top (a cluster of runs at exactly +17.51 pt in the arm's out-run list) and the column
content itself (`INNSA` at dy 316, `Auto components` at 43). The next attempt on this row should
measure the table's TOP edge and the cell text placement, not the row height: the row-height family
(declaration, bucket, dither, rung, hRule) is now closed on measurement.
