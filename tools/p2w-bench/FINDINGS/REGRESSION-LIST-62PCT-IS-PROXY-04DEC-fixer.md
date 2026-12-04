# 38 of the 67 "regressions" have lost nothing in Google — measured, and the work list is now 52, not 90

**04 Dec 2026, fixer slot 19:15 IST.** Instrument change in `tools/p2w-bench/pending.py`. No engine change.

## The question

`pending.py` put 67 `[regression]` rows at the top of the work list, each justified by one sentence:
*"share5 rose against the 15 Nov baseline, so a commit since then made it worse."* share5 is a
**LibreOffice** measurement. The charter's first non-negotiable is that **Google is the truth and
LibreOffice is a proxy that hides what the phone shows.** The list had no way to tell a document whose
Google render got worse from a document whose proxy number got worse while Google did not notice.

The existing code closed a row only when the document was **fully clean** in Google (0 failed checks,
total ≥ 42). A document that still fails three checks but failed the *same* three before the rise stayed
at the top of the list, indistinguishable from one that had lost a check.

## The rise has one cause, and it is a date

Two independent routes, same answer:

1. `git log` on the engine sources between the 15 Nov baseline (`ead0d0e`) and HEAD, plus a render of the
   target document at each candidate commit and its parent. Exactly one commit raised share5 on the
   documents at the top of the list: **`8fb4f503` (27 Nov)** — *"table gap spent as w:before (70%),
   pitch-bound rows declared 10 twips under…"*. It declares a pitch-bound table row 10 twips (0.5 pt)
   under its height. Everything from that commit to HEAD moved the same documents by **0.0 to −0.5**.

2. Measured on `boq-tender-bill-of-quantities` (LibreOffice, `benchmarks/p2w.py measure_doc`):

   | engine | share5 |
   |---|---:|
   | `ead0d0e` (15 Nov baseline) | 7.10 |
   | `c11b57a8` (parent of the rung) | 0.62 |
   | `8fb4f503` (rung lands) | 41.95 |
   | HEAD `89263eab` | 41.48 |
   | HEAD with `ROW_RUNG_UNDER_TW = 0` | 0.62 |

   The instrument is calibrated at both ends: 7.10 and 41.48 are exactly the `RANKING-BASELINE.csv` and
   `RANKING.csv` rows for this document. `8fb4f503` alone accounts for +41.33 of the rise; `89263eab`
   (04 Dec) *improved* it by 0.47.

So "the last Google verdict committed before 27 Nov 02:13:46 UTC" is a well-defined reference for every
document on the list, without guessing which commit moved which document.

## What the reference says

Of the **73** share5 regressions, comparing today's failing-check set against that reference:

| | documents |
|---|---:|
| lost no Google check since the rung | **45** |
| lost at least one | **28** |

Cross-checked by a second, independent reading of the same git history (a separate agent, count-based
rather than set-based, top 40 only): **15 worse / 13 neutral / 12 better** — the same ~62% that lost
nothing. On the 41 documents both methods cover, they **agree on 38**. The 3 disagreements
(`balance-sheet-and-profit-loss`, `79_inr_indian_digit_grouping_table`, `payslip-label-left-amount-right`)
are all mine-says-worse / theirs-says-neutral, i.e. this change errs toward keeping work.

## The change

`pending.py` gains `_google_before_rung()`: it reads `git log` once, then **one** blob read per document
for the newest pre-rung commit that touched `benchmarks/gverify/<doc>.json`. A row is moved to the
proxy rows — **not deleted** — when the document's current failing set contains nothing that was not
already failing at that reference. Guards:

- The reference must have been offered **no more** checks than today. A check that was not offered cannot
  be lost, so a shrank universe keeps the row as work. (Measured: 0 documents hit this.)
- If the history cannot be read at all (shallow clone, no git), the function returns `{}` and every row
  behaves exactly as before. The change can make the list more honest, never blinder.
- Only the documents on the regression list are resolved; all 244 cost 9.2 s against 6.3 s for these.

## Measured before and after

| | before | after |
|---|---:|---:|
| `PENDING` | **90** | **52** |
| `[regression]` rows | **67** | **29** |
| closed by a measurement (proxy) | 17 | 55 |
| newly promoted to regression | — | **0** |

38 rows demoted. **0** rows promoted. Every demoted row was checked against the independent measurement;
every row that the independent measurement says lost a check is still a regression row.

Spot check of the 10 smallest-delta demotions, read straight from the store:

| document | pre-rung Google | now | new failing checks |
|---|---|---|---|
| `300_prescription_rx` | 45/47 | 45/47 | none |
| `71_invoice_space_aligned_no_rules` | 41/42 | 41/42 | none |
| `344_customs_declaration` | 42/47 | **43/47** | none |
| `403_crossword_puzzle` | 41/42 | 41/42 | none |
| `23_timetable_grid_txtpos` | 45/47 | 45/47 | none |
| `323_credit_card_statement` | 40/47 | 40/47 | none |
| `25_signature_block_underscores_txtpos` | 38/42 | 38/42 | none |
| `383_api_docs_page` | 41/47 | 41/47 | none |
| `question-paper-marks-right-margin` | 40/42 | 40/42 | none |
| `372_timesheet_grid` | 45/47 | 45/47 | none |

## What this does NOT say

- **The share5 debt is real.** Those 38 documents are still worse in the LibreOffice proxy than on
  15 Nov, and the rows are still printed — at the end, as `regression-proxy`, exactly as the existing
  fully-clean rows were. Nothing was deleted.
- **It does not say the rung is wrong.** For `mobile-bill` and `electricity-bill` the rung took Google
  46/47 → 47/47, and `boq` went 45/47 → 46/47 across it. The rung is right for Google and about
  0.5 pt/row wrong for LibreOffice, which lays a declared `trHeight` ~1:1 while Google does not. That is
  a renderer disagreement, not a defect in either renderer.
- **It does not close the 29 that remain.** Those lost at least one Google check. Their composition is
  mixed — `59_shape_anchor` ×6, `27_text_off_page` ×5, `18_displacement` ×4, `46_text_crossing_rule` ×4,
  `04_chars_missing` ×3, `44_header_footer` ×3 — and several are single-check moves inside the ±1 band
  the store shows between consecutive builds (696 consecutive same-universe pairs: 80% unchanged, 13%
  move by one). The four that lost `18_displacement` are the ones that ask share5's own question and
  should go first; the rest are worth one re-measurement before a run is spent on them.

## Next run's one job

`pending.py` item 1 is now `very-long-single-column-table` (share5 6.87 → 38.84, 43/47, lost
`04_chars_missing`, `18_displacement`, `27_text_off_page`, `44_header_footer`). It and
`table-across-page-break-repeated-header` (42/47) fail the **same four checks** — one construct, two
documents, and both lost a Google check across the rung. `balance-sheet-and-profit-loss` (45/47) and
`mutual-fund-statement` (42/47) share `18_displacement` + `27_text_off_page`.
