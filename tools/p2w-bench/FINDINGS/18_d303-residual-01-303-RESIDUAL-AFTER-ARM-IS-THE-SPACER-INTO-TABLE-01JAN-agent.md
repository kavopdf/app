# 18_d303-residual-01 — where 303's residual dy is after attempt 109's arm

**1 Jan 2027**, sub-agent `18_d303-residual-01`, read-only, on the two real Google renders
`p303a.pdf` (HEAD) and `p303d.pdf` (the arm) against the source.

* The arm cut the body slope from **+0.688 to +0.373 pt/line** (slope +0.0315 -> +0.0106 pt per pt
  of page) and out-of-tolerance lines from 17 to 10.
* **+7.002 pt of the +9.530 pt worst dy sits at ONE step**: from `MEDICATION ON DISCHARGE` across
  the empty spacer paragraph (para 16, `w:before=158 w:line=69 exact`, a 1 pt paragraph mark) into
  the table's first cell row (para 17, `w:before=67 w:line=189 exact`). Declared 24.15 pt against
  the source's 22.50 pt gap; Google lays 29.50 pt. Both paragraphs are byte-identical in the two
  .docx — the arm never touched that step.
* The spacer's gap is **227 tw**, under `SPACER_FOLD_MIN_TW = 301` (DocxWriter:425), so attempt 91's
  spacer fold does not reach it. That floor was set because the fold raised n_out on
  eq-fraction-03 (301), form16-part-b (168) and **table-with-no-header-row (247)** — a solo-18
  document. So the floor cannot simply be lowered; the next run needs a discriminator.
* Two paragraphs escaped the arm on feasibility: para 03 (9.5 pt, pitch 220 tw < box 231 tw) and
  para 05 (8.5 pt, under the 9.5 pt floor, nb = -4.55). Both are inside tolerance today.

Measurements: `303_discharge_summary_arm_measurements.csv`.
