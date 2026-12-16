# NO QUANTITY IN THE PAGE MODEL SEPARATES THE NINE REFUSALS FROM WHAT THE CROSSING-GAP CLAMP ALSO FIRES ON

**Engine fingerprint `19282927258e6ed6`** (`regress.engine_fingerprint("docx")`), tree `be80a9f`.
244 of 244 corpus PDFs converted on the UNMODIFIED tree with `-Dp2w.debugFlow=1`. No tracked file was
modified; gap geometry came from an instrumented **copy** whose only addition is a print, proved inert
by comparing every `AUTOPAGE` line against the tree build: **0 differ**.

## What was measured

Per page, from the model itself: `exact`, `extra`, `budget`, `auto`, and every top-level `w:before`
with the modelled height above it. 187 documents have a rewritten page (225 pages); 57 are
never in scope. The trigger was reproduced as the arm states it: on a page where `auto + extra >
budget`, the first gap whose bottom (`prefix + extra·prefix/total + value`) passes the sheet fixes the
crossing point, and the largest gap at or below it is clamped by `min(value, debt)`, `debt = auto +
extra − budget`. The nine are `benchmarks/gverify/*.json`, `status == page_count_refused`.

**The trigger fires on 125 of 244 documents and 7 of the 9 refusals.** The arm's own record is 84
documents and 1 refusal, which I cannot reproduce from anything its write-up states (its own §1 diff
shows it moved `330_cad_drawing_sheet`, which it claims it did not reach); read on the pre-rewrite
page the same rule gives 131, taking the largest crossing candidate instead of the first gives 92.
All readings lie between 84 and 131; the verdict is the same in each.

Two refusals it cannot reach: `eq-matrix-05` (rewrite abandoned, `auto` 8324 < `exact` 8447) and
`script-devanagari-heavy-08` (no rewrite: 12791 against a 16836 sheet, no excess charged). **Any
threshold on a trigger quantity therefore has a floor of 2 false negatives out of 9.**

## Per document, max over its firing pages

| document | fires | extra | extra/exact | (auto+extra−budget)/budget | gap/budget | (auto−budget)/budget |
|---|---:|---:|---:|---:|---:|---:|
| 041122-Account_Opening_Form | 5 pp | 7189 | 0.430 | 1.413 | 0.069 | 0.986 |
| Account_Opening_Form_Fillable_filled | 5 pp | 7189 | 0.430 | 1.413 | 0.069 | 0.986 |
| Prakashan_Print_Fidelity_Handbook | 4 pp | 6801 | 0.360 | 0.636 | 0.105 | 0.232 |
| 300_prescription_rx | 1 p | 2751 | 0.172 | 0.153 | **0.461** | **−0.010** |
| 330_cad_drawing_sheet | 1 p | 766 | 0.068 | 0.051 | 0.169 | −0.013 |
| itr-computation-with-slab-table | 1 p | 866 | 0.052 | 0.066 | 0.049 | 0.015 |
| price-list-right-aligned-amounts | 1 p | 1077 | 0.067 | 0.025 | 0.113 | −0.039 |
| eq-matrix-05 | **no** | — | — | — | — | abandoned |
| script-devanagari-heavy-08 | **no** | — | — | — | — | no rewrite |
| **118 non-refused documents that fire** | 1–2 pp | 834–19957 | 0.051–1.411 | 0.015–1.305 | 0.029–0.647 | −0.392–0.166 |

Best capture of the nine at **zero** false positives:

| quantity | best capture at FP = 0 | non-refused docs inside the refused range |
|---|---:|---:|
| `extra` | 0/9 | 93/118 |
| `extra/exact` | 0/9 | 87/118 |
| clamped gap (tw) | 0/9 | 93/118 |
| clamped gap / budget | 0/9 | 93/118 |
| `(auto+extra−budget)/budget` | 2/9 | 117/118 |
| `debt` | 2/9 | 117/118 |
| `(auto−budget)/budget` | 3/9 | 74/118 |
| number of firing pages | 3/9 | 118/118 |

Four of the eight cannot catch one refusal without catching a clean document. The three that catch
anything catch only the three multi-page refusals — the three the construct does **not** clear. The
one it does clear, `300_prescription_rx`, sits at `(auto−budget)/budget = −0.010`, under the sheet in
the model and inside the non-refused range, as do `330` (−0.013) and `price-list` (−0.039); the single
zero-FP threshold that exists (0.232) excludes all three.

The model's own claim is neither necessary nor sufficient: 29 documents have a page over the sheet
with **no** `extra` charged — 4 refusals, 25 not — and 5 of the 9 never are. `debt` is
defined so the clamped page lands exactly **on** the budget, so "slack after the clamp" is identically
zero on every firing page and carries no information.

## Verdict

**No quantity in the model's own numbers separates them, and here is the overlap.** `extra` runs
834–19957 clean against 766–7189 refused; `extra/exact` 0.051–1.411 against 0.052–0.430; the judged
overrun 0.015–1.305 against 0.025–1.413. The refused range sits strictly **inside** the clean range on
every quantity, so no monotone threshold on any of them — or on any pair, the ranges nesting —
admits the nine without admitting tens of the 118. `eq-mixed-06` (extra/exact 1.411), `product-catalogue-code-left-price-right` (1.244),
`newsletter-3col-header-footer` (1.184) and `350_question_paper` (0.166 modelled overrun, no excess)
are one page in Google.

## The number that would settle it

Not a threshold — a **calibration**. What the trigger needs is the model's *error* per construct,
`r = Google's laid height − (exact + extra)`: negative (over-charged) on the clean documents, positive
(under-charged) on `330`, where 608 tw of judged overrun needed 1500–1900 tw to clear. Three numbers
would settle it — the twips Google lays per line above the writer's charge for (a) body flow, (b) a
table cell, (c) an in-column layout table, the last being the site
`FINDINGS/THE-IN-COLUMN-CHARGE-IS-THE-OVERCOUNT-16DEC-agent.md` names. Measured on a render, those
three turn the crossing test into an identity instead of an estimate.
