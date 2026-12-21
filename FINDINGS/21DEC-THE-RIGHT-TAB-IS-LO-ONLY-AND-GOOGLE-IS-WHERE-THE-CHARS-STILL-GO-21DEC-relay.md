# 21 Dec — the right tab is LO-only, and Google is where the characters still go

Row 1 of `pending.py` (STAGE B: both refusal counts are 0, so the pending list is the work) is
`[regression] 07_stamp_over_table`, attempts 3 of 5, share5 1.82 on 15 Nov -> 4.05 today,
Google 35/42. This is attempt 4, and it is a negative result with a measured mechanism.

## What the document is

One page, a job-work invoice: a title block, a ruled 6-column line table, then a **3-column summary
row** carrying four label/amount pairs (Total job work charges, CGST, SGST, Grand Total) and, over the
line table, a rotated stamp ("QUALITY APPROVED / KAVERI TEXTILES").

## The defect, in the emitted XML

The summary row is `w:trHeight 1806 hRule="exact"` with three cells 6020 / 2747 / 2018 tw. The label
and the amount of each pair are written into the **middle** cell (2747 tw = 137.35 pt) as one
paragraph separated by a tab stop:

| pair | tab stop written | cell width |
|---|---:|---:|
| Total job work charges / 2,81,120.00 | 2747 | 2747 |
| CGST @ 6% / 16,867.20 | 2889 | 2747 |
| SGST @ 6% / 16,867.20 | 2889 | 2747 |
| Grand Total / 3,14,854.40 | 2562 | 2747 |

A stop at the cell's own width leaves no room behind it, and one at 2889 is *outside* the cell, so the
amount after each tab wraps to a second line. The row's height is `exact`, so the extra lines are not
paid for — they are clipped. `04_chars_missing` render **30** (LO) and **29** (Google): the last pair,
"Grand Total" + "3,14,854.40", is gone from the page entirely, and the third cell of the row is an
empty paragraph with `w:line 1 exact`.

## The arm

Inside a cell, when `stop + field width > cell text width`, emit `w:tab w:val="right"` at the field's
own right edge (clamped to the cell) instead of `w:val="left"`. A right tab keeps the field's right
edge where the page drew it, grows leftwards, and cannot wrap. 25 lines in `DocxWriter`'s field-row
tab loop, guarded by `ctx.inColumn`.

Emitted for this document: `left 2747/2889/2889/2562` -> `right 2747/2747/2747/2647`.

## Measured, both renderers, HEAD vs the arm

| | HEAD | arm |
|---|---|---|
| **Google** (probe-docx, real Drive round trip, both byte sets) | **35/42** | **35/42** |
| 04_chars_missing | 29 | 29 |
| 43_within_10pt_x | 95 | 95 |
| 47_margins | 4 | 4 |
| 59_shape_anchor | 1 | 1 |
| **LibreOffice** | **37/42** | **37/42** |
| 04_chars_missing | 30 | **0 - PASS** |
| 43_within_10pt_x | 97 | 95 (newly fails) |
| 47_margins | 2 | 4 |
| max body `dy` (18_displacement) | +43.81 | **-6.09** |

Both Google probes are in this run, at the same hour, on the same folder, with different bytes
(`probe-36fa1aef` = arm, `probe-11540d6b` = HEAD) and different Doc ids — so the identity is a
measurement, not a cached file.

## The result, and why it is not landed

**LibreOffice honours the right tab and Google does not.** In LO the construct does exactly what it
was built to do: the 30 characters come back, the four amounts stop wrapping, and the vertical cascade
the wraps caused collapses from +43.81 pt to -6.09 pt. In Google every one of the seven failing checks
reads the identical value on both byte sets, to the character.

That is the whole of the arm's licence: a construct Google ignores is not a fix, whatever LO says.
Reverted; engine rebuilt; `document.xml` is byte-identical to HEAD's and the LO verdict re-measured
back to 37/42 with its original fail set.

## What it proves for the next run

1. **The wrap in Google is not caused by the tab stop.** Changing a left stop at the cell edge into a
   right stop changes nothing there. So Google's 29 missing characters and its displaced summary rows
   come from something else in the same row — the `hRule="exact"` height and the empty third cell are
   the two candidates, and neither has been tested.
2. **The row's third cell is empty and the amount is not in it.** The source draws the amounts ending
   at page x 552 pt, which is inside the third column (494..595 pt), not inside the second. The
   faithful fix is the table-inference one: assign the amount field to the third cell. That would put
   the right edge where the page has it (a right tab at 58 pt inside a 101 pt cell fits) and it is the
   only arm on this document that can fix `43_within_10pt_x` as well as `04_chars_missing`.
3. **A right tab is worth nothing on the Google leg.** Do not spend another build on tab-stop
   constructs for a displacement defect; spend it on the cell the field belongs in.
