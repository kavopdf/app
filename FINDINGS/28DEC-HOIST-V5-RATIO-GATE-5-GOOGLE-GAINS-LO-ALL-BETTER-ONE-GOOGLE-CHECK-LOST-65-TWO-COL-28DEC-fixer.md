# Hoist v5 with the 0.75 merge gate: five Google gains, LO all better, one Google check lost on `65_two_col` - REVERTED

**28 Dec 2026 · fixer slot 16:57 IST · 04_chars_missing attempt 6 · REVERTED**

## The change (on top of `FINDINGS/TXBX-HOIST-V3-28DEC.patch`)

1. `DocxWriter.anchorBox`: `if (ctx.inHoist) wPt = Math.max(4f, Math.min(wPt, ctx.pageWidthPt - b.x));`
   (a hoisted line's advance is an estimate; the 1.12 + 1.5 em pad pushed the box off the sheet and
   `anchor()` clamped it left - 18 of 59 lines on policy-2col moved 7.9-58.3 pt).
2. `DocxWriter.flowFromBox`, zero-gap anchor branch: when `ctx.inHoist`, restore `flowY`,
   `lastBaseline`, `lastLinePt` after `anchorBox` (a box is anchored to the page and its carrier
   paragraph is `w:line="1"` exact, so the renderer's flow does not move; the model did).
3. `merge-baseline-paragraphs.py` `_continues`: `before + line < 0.75 * _natural_tw(p)` (was
   `< _natural_tw(p)`). A fragment at 0.78-0.98 of a line is the NEXT PDF line: eq-inline-01's
   fragment at 258 of 264 twips (0.977) dragged a second line of prose into the merged paragraph,
   which then wrapped in LibreOffice and drifted the flow 56.8 pt.

## Measured - Google, gcheck release `p2w-hoistv5-28dec`, suffix `hoistv5`, 13 of 13 measured, 0 refused

| document | before | after |
|---|---:|---:|
| 323_credit_card_statement | 36/47 | **42/47** |
| 322_mutual_fund_factsheet | 35/47 | **37/47** |
| academic-paper-ieee-2col-abstract | 38/47 | **39/47** |
| eq-inline-01 | 33/42 | **34/42** |
| policy-2col-spanning-section-heading | 32/42 | **33/42** |
| 65_two_col_full_width_figure_caption | 34/42 | **33/42** - lost `23_line_pitch` |
| 041122, 400_comic, 66_two_col, 69_two_col, Account_Opening_Form_Fillable_filled, Prakashan, gst-invoice | - | unchanged |

## Measured - LibreOffice share@5px (p2w.measure_doc), every moved document, all equal or better

| document | baseline | this build |
|---|---:|---:|
| eq-inline-01 | 33.09 | **20.77** |
| policy-2col-spanning-section-heading | 6.38 | **2.36** |
| 66_two_col_footnotes_bottom | 78.06 | **7.28** |
| 69_two_col_legal_numbered_clauses | 17.71 | **3.38** |
| 65_two_col_full_width_figure_caption | 12.16 | **3.44** |
| 322_mutual_fund_factsheet | 7.04 | **0.00** |
| 323_credit_card_statement | 4.55 | **0.05** |
| gst-invoice-horizontal-rules-only | 46.21 | **41.50** |
| 041122, Account_Opening_Form_Fillable_filled, Prakashan, academic-paper, 400_comic | - | unchanged |

## Why it cannot land

**One Google check is lost**: `65_two_col_full_width_figure_caption` 34 -> 33, `23_line_pitch`.
Its continuation ratios are `0.944, 1.0 x 4, 1.059 x 6, ...` - the 0.944 fragment is dropped by the
0.75 gate and the merged paragraph changes. `regress.py` refuses a document that fails more Google
checks than it did, and Google is the authority. No LibreOffice improvement buys it back.

The threshold cannot be raised to keep 0.944: measured at 0.96, eq-inline-01's share@5px is
**48.2** (the wrap survives; its 0.778 fragments still merge), i.e. the hoist regression returns.
The usable window is (0.683, 0.778) - eq-matrix-05's largest continuation is 0.683 - and
65_two_col's 0.944 lies above it.

## What the next run knows

* The 0.75 gate does keep `eq-matrix-05`'s two merges (byte-identical, no page-count refusal: the
  earlier indent-equality guard turned eq-matrix-05 into a `page_count_refused`).
* The remaining blocker is one document and one check: 65_two_col's 0.944 continuation. A gate that
  is about the *wrap* rather than the ratio does not separate them either (measured by the
  sub-agent: eq-matrix-05's second merged paragraph wraps in LibreOffice too).
* Nothing landed: engine `2adf93eb9e144e04`, corpus 244/244 reconverted, 0 moved, `regress.py
  --check` PASS, the gverify / gverify-lo records restored from HEAD.
