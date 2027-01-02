# Attempt 130 (2 Jan) — `laidTw` is border-aware and one bucket lower, built, and REFUTED on the class

Fixer run 02 Jan 2027. Class `18_displacement`. Google clean 48 of 244, LibreOffice 81 of 244,
refused 0/0, snapshot CLEAR. **Outcome: reverted — the change made both documents it was measured
on WORSE in Google.**

## The law it rested on

Two synthetic Google renders (sub-agent `18_dbefore-trheight-probe`, this run,
`FINDINGS/18_dbefore-trheight-probe-02JAN-agent.md`) and one real document render (sub-agent
`18_d365-render-01`, `FINDINGS/18_d365-render-01-...-02JAN-agent.md`) gave:

* `w:trHeight` binds as a floor: laid row height = max(**round(d/15) x 15**, cell content).
  A borderless probe table laid 300 -> 15.0001, 350 -> 17.25, 400 -> 20.25, 500 -> 24.75,
  600 -> 30.0 tw, all to < 0.001 pt.
* The engine's `laidTw()` = `(round(d/15) + 1) * 15` is one bucket too high. The +15 tw it bakes
  in is the table's horizontal RULE: the four tables the +1 law was read off (320, 303, 341) all
  carry `insideH single sz=3` (2 x 0.375 pt = 0.75 pt = 15 tw a row) and `round(d/15)*15 + 15`
  reproduces every number in `18-LAID-HEIGHT-...-04DEC-fixer.md`.
* A real borderless document agrees: `41_coloured_headings_white_bg` declares 350 tw for an 18.0 pt
  pitch and its stored dy falls 0.70 pt a row (round(350/15)*15 = 345 = 17.25), not flat.
* `w:before` is honoured exactly 1:1 at every value from 1 to 300 tw (probe A).

## The arm

`laidTw(int declaredTw, int ruleTw) = round(declaredTw/15f)*15 + 2*ruleTw` (`ruleTwHere` is
(szAbove+szBelow) x 20/16, half of each border, so a sz=3 bordered row still pays 15 tw and a
borderless table pays 0). `rungRepairs()` takes the rule width and the three call sites pass it.
Byte-identical on every bordered table; it only changes the rung decision on borderless tables.

## Built, converted, measured

* engine built (7 s), corpus converted 244/244 (two slices).
* **63 of 244 `word/document.xml` moved**; **12 of the 44 solo-`18_displacement` documents moved**:
  22_invoice_four_columns_txtpos, 25_signature_block_underscores_txtpos, 303_discharge_summary,
  325_demat_holdings_statement, 365_recipe_card, 381_incident_report_timeline,
  41_coloured_headings_white_bg, marksheet-subject-left-marks-right,
  marksheet-university-consolidated, payslip-label-left-amount-right,
  price-list-right-aligned-amounts, salary-slip-corporate.
* the rung is removed where it was taken: `41` 350 -> 360 tw, `365` 290 -> 300 tw.
* `regress.py --check` **REFUSED**: 63 documents carry no measurement of the bytes this change
  produces, and `50_invoice_coloured_total_row: w:before-any 53 now, the mark has 52`.

## Measured in Google (two real renders, before and after, same instrument)

| document | HEAD: failed / med_dy / n_out / worst | arm: failed / med_dy / n_out / worst |
|---|---|---|
| `365_recipe_card` | 18_displacement / 1.2 / 17 / 17.4 | 18_displacement / **6.1** / **40** / **25.0** |
| `41_coloured_headings_white_bg` | 18_displacement / 10.0 / 29 / 15.0 | 18_displacement **+ 23_line_pitch** / **19.8** / 29 / **33.5** |

**Both worse. 0 documents cleared, 1 document gained a check (23_line_pitch), 0 lost.** Reverted,
corpus reconverted on 67b6838169db6e7a, and both documents re-rendered and re-collected on the
reverted bytes so the store describes the tree again (365 med_dy 1.2 n_out 17; 41 med_dy 10.0
n_out 29, both on 67b6838169db6e7a).

## Why it failed

Removing the rung makes each borderless row 0.75 pt taller, which is exactly the drift it was
meant to repair — **and the drift was compensating**. On `365_recipe_card` the ingredient table's
12 rows grow 0.72 pt each, which pushes the whole METHOD block +8.6 pt further down: its ramp
already ran +4.18 pt a step and now runs to +25.0. On `41_coloured_headings_white_bg` the rows
were the only term that had kept dy falling; making them exact lifted the whole table +0.75 a row
to a constant +30 and crossed `23_line_pitch`.

The lesson for the next run: **a term that is exactly right in isolation is not a repair while
another term is wrong.** The +1 bucket was compensating for the +10..+20 pt offset that the
constant-offset decomposition (`18_dconstant page offset-01`) could not attribute to any
docx-visible quantity. Fix the offset first; the row law after.
