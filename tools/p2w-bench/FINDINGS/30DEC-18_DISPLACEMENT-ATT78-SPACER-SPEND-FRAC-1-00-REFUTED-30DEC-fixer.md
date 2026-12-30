# 18_displacement attempt 78 — `SPACER_SPEND_FRAC` 0.70 → 1.00: 131 documents measured in Google, 5 gains, 8 losses, REFUTED

**30 Dec 2026, fixer slot 19:03 IST, Stage C.** Google refused 0 of 244, LibreOffice refused 0 of 244,
GATE-SNAPSHOT CLEAR, Google clean 40 of 244, LibreOffice clean 76 of 244, txt 243 of 244.

## The arm

Attempt 76 measured Google laying an **empty** table-spacer paragraph at ≈ 1.87 + 1.73·L pt for a
declared `w:line` of L pt, not the `2.5873 · max(L/240, 0.06)` (= 0.216·L) the `SPACER_SPEND_FRAC`
comment in `DocxWriter.java` assumes. Under that model the engine's 70 / 30 split of a gap `want`
lays `0.70·want + 1.87 + 1.73·0.30·want = 1.87 + 1.219·want` — **0.219·want too much** (1.1-4.4 pt on
the 43 solo-18 documents that carry a spacer).

The one-line arm: `SPACER_SPEND_FRAC = 0.70f` → `1.00f` (`DocxWriter.java:160`), i.e. put the whole
gap in `w:before` and leave only the hairline (1 tw) in `w:line`. **LO-neutral by construction** —
`before + line` still equals the gap to the twip, so LibreOffice and Word see the identical page, and
only Google moves.

## What was run

* engine built, corpus reconverted 244/244 (4.5 min, engine `a39e68b9b61f62a1`)
* `docx-moved.py`: **131 of 244** `word/document.xml` moved (the spacer is not unique to the solo-18
  documents)
* all 131 measured in Google: release `p2w-att78-spacerfrac-30dec`, suffix `att78frac`,
  `gcheck.py --stems-from` in five calls
* compared against the committed HEAD record for the same document

## Result — 118 unchanged, 5 gained, 8 LOST, 0 page-count refusals

**Gains (5):**

| document | check gained |
|---|---|
| `29_dot_leaders_txtpos` | `18_displacement` → **would have been the 41st clean** |
| `07_stamp_over_table` | `59_shape_anchor` |
| `324_loan_amortisation_schedule` | `44_header_footer` |
| `74_balance_sheet_indented_subitems` | `43_within_10pt_x` |
| `table-across-page-break-repeated-header` | `59_shape_anchor` |

**Losses (8):**

| document | check lost |
|---|---|
| `306_clinical_protocol_synopsis` | `59_shape_anchor` |
| `374_org_chart` | `59_shape_anchor` |
| `390_wide_data_appendix` | `59_shape_anchor` |
| `393_spectrum_peak_table` | `59_shape_anchor` |
| `gst-invoice-multipage-item-table` | `59_shape_anchor` |
| `purchase-order` | `59_shape_anchor` |
| `script-devanagari-heavy-08` | `25_invisible_text` |
| `script-tamil-01` | `25_invisible_text` |

**REFUTED.** One clean document gained against eight documents made worse is the trade the hard rule
forbids (OWNERSHIP 4d). Engine reverted to `617f6a1e08ffe11c`, corpus reconverted (docx-moved 0 of
244), the 131 store records restored to HEAD, `regress.py --check` PASS.

## What it proves, and what the next run should take from it

1. **The spacer dose is real and it is not one-directional.** Moving 0.219·want of Google's laid gap
   moves 13 documents and it moves them in both directions — so the residual on these documents is
   not "the spacer is uniformly too big", it is a signed per-document error that a single constant
   cannot fix. Do not re-run this constant at any other value: 0.70 and 1.00 bracket it.
2. **`59_shape_anchor` is the check that pays for it** (6 of the 8 losses). Any future spacer arm must
   be screened against `59_shape_anchor` first.
3. **The measurement is reusable**: release `p2w-att78-spacerfrac-30dec` holds all 131 arm builds,
   and the 131 per-document Google records were produced in five ~290 s calls — this is the shape a
   table-construct arm costs now.
4. **The spacer is not the class's dominant term** (attempt 76: deleting it on 303 leaves 12 runs out;
   attempt 77: the +1.00 pt per body→7 pt-heading step is the heading's `w:before`).
