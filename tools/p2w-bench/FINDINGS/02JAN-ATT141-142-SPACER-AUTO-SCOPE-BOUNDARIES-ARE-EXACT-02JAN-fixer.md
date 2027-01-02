# 18_displacement, 2 Jan — the spacer-auto arm's two scope boundaries are EXACT (attempts 141 and 142)

**2 Jan 2027 fixer run.** Stage C. Google 49 of 244 clean, LibreOffice 81 of 244, page-count
refusals 0/0, snapshot CLEAR, .txt 243 of 244. Class `18_displacement` (186 docs, 43 solo).

The landed spacer-auto arm (attempt 136, 2 Jan) reaches **1 of the 43 solo-18 documents**
(`370_offer_letter`), because its document scope is
`anchored-shape count <= SPACER_AUTO_MAX_ANCHORS (2)` AND `spacer gap > SPACER_AUTO_MIN_GAP_TW (200)`
(DocxWriter.java:456, :466). Both numbers were set from a measured loser. This run measured what
happens when each is moved — one widening per attempt, both reverted.

## Attempt 141 — anchor cap 2 → 23. REFUTED.

The cap was set because attempt 112's losers had anchor counts 24..456 and its gainers 0 and 14.
23 is the largest value strictly below the lowest measured loser (374_org_chart, 24).

Built engine `3171704ec8300d4c`, 244 converted, **11 of 244 word/document.xml moved** (4 solo-18).
All 11 measured in Google AND LibreOffice (release `p2w-att142-anchorcap-02jan`, suffix
`att142anchor`, 11/11 scored, 0 refused):

| document | anchors | Google before | Google after | lost |
|---|---:|---|---|---|
| boq-tender-bill-of-quantities | 3 | 45/47 | 44/47 | 59_shape_anchor |
| two-tables-stacked-with-no-gap | 8 | 46/47 | 45/47 | 59_shape_anchor |

0 gained a check, 0 became clean, LibreOffice unchanged on all 11 (the arm conserves
`before + line = spacerTw` to the twip).

**The cap is not the conservative end of a gradient.** The FIRST anchor count above 2 (boq, 3
anchors) already loses `59_shape_anchor`. Attempt 112's boundary at `<= 2` is exact and no
anchor-count widening exists. Reverted.

## Attempt 142 — gap floor 200 → 164 tw. REFUTED, but the dose is in the right direction.

The floor is above attempt 135's worst loser (`report-2col-table-spanning-both-columns`, gap 163
tw, 19 → 38 runs out). Only two solo-18 documents sit between 163 and 200 and inside the anchor
cap: `302_radiology_report` (gap 197) and `316_contract_with_schedules` (gap 167).

Built engine `66983eb831338063`, 244 converted, **1 of 244 moved** (302 only — 316's 167 tw gap
never reaches the spacer branch). Measured (release `p2w-att142-gapfloor-02jan`, suffix
`att142gap`): 302_radiology_report 41/42 → 41/42, LibreOffice 42/42 unchanged, **n_out 30 → 30**
against a budget of 2. But **med_dy 12.6 → 7.7, worst_dy 21.0 → 16.1, worst_over_tolerance
9.22 → 7.06**: the arm lifts the right way and a single 9.85 pt spacer's 4.9 pt lift cannot close
a 30-run page. Reverted.

## Two sub-agents, both read-only, one positive finding

* **`18_displacement` rule audit** — of the 43 solo-18 documents, **the count clause
  (`n_out > max(2, ceil(0.05 n))`) fires in all 43**; count+tail 40, count+every_run_out+tail 1
  (417_rotate180_and_mirrored), count only 2. **No document is convicted by the tail clause alone
  or by every_run_out alone.** One document is a count-clause false positive by the reader's
  standard: **`report-2col-table-spanning-both-columns`** — one failing page, 90 runs, budget 5,
  n_out 19, worst displacement 5.09 pt (the 20 pt title, tolerance capped 4.5), largest excess
  over tolerance anywhere 2.05 pt, **14 of the 19 out runs exceed their tolerance by less than
  1 pt** (two by 0.02 pt), med_dy 1.7 pt — below the check's own 2 pt calibration knee. The check
  was NOT changed: 0.35 em is the calibrated rule and weakening it to pass one document is
  silencing a detector. Recorded as a finding for whoever owns the calibration.
* **Source-side separation** — no source-side feature separates the 43 from the 49 clean. The
  only perfect separators (n_out, frac_out, n_bad_pages) are definitional. Best genuine source
  feature is `runs_matched` (median 84 vs 24; threshold >= 34 gets 39/43 solo-18 and 40/49 clean
  — 9 clean false positives including tabular clean documents). Text-derived proxies say the
  class is tabular / numeric / multi-column (mean columns per line 3.25 vs 1.28, numeric-token
  fraction 0.20 vs 0.04, table-row fraction 0.76 vs 0.13) but the clean distribution overlaps
  over its whole upper range; 5-fold AUC 0.87. The population is one continuum of tabular
  documents with a severity only the render reveals.

## What the next run should not re-try

Anchor cap widening (any value > 2 loses at 3) and gap-floor lowering (measured right-direction
but 4.9 pt against a 30-run page). Both are now measured, not modelled.
