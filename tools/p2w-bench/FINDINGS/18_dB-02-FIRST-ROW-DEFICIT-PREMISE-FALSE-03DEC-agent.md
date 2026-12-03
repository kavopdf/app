# The "75-twip first-row deficit" does not exist in the emitted XML, and 72_bank is the unruled construct

Agent measurement, 3 Dec 2026, deployed by fixer run 20:26. The lead was: the first row of a ruled table
declares ~75 twips less than the PDF's first rule gap, and closing it would clear 18_displacement on
bank-statement-shaped documents.

## The premise fails before any code change

- Declared `w:trHeight` row 0 against the PDF's first rule gap (PyMuPDF rule y's):
  `marksheet-university-consolidated` 370 vs 368 twips (+2); `eway-bill` 350 vs 368 (-18).
  The lead predicts -75. Largest deviation anywhere in the proof set: -18 twips (0.9 pt).
- `72_bank_statement_no_rules_right_amounts`, the target-shaped document, draws **no interior rules** (only
  the page frame at y=84.0 / 793.89), so it is the *unruled* table construct and a ruled-row-0 fix cannot
  reach it. The ~74-twip first-row error in the repo belongs to that construct
  (`ROW0-TABLE-TOP-DERIVED...-0740-relay.md:60-70`), placed from `t.rowTopPt`, not from `rowEdge[0]`.
- Code agrees: on the ruled pass `rowEdge[0]` *is* the table top (`PdfToWord.java:8062-8066`), so
  `rowEdge[1]-rowEdge[0]` at `DocxWriter.java:6460` already is the page's first gap.

## Before-state (LibreOffice proxy)

| document | verdict | med_dy | worst | n_out/budget |
|:--|:--|--:|--:|:--|
| 72_bank_statement_no_rules_right_amounts | 41/42, 18 only | +1.7 | 4.31 | 5/4 |
| marksheet-university-consolidated | 46/47, 18 only | -3.5 | 7.48 | 95/9 |
| eway-bill | 46/47, 18 only | -4.0 | 7.07 | 86/7 |
| 320_balance_sheet_statutory | 47/47 PASS | +0.3 | 0.80 | 0/4 |

## Verdict

REFUTED at the premise; no engine edit was warranted. The signature on marksheet and eway-bill is a pitch /
ladder error (large out-run populations with a negative median), not a first row written short, which would
lift the block instead. The one near-one-row failure (5 out, worst 4.31) is the unruled bank statement, whose
table top comes from `rowTopPt` - that is a different field and a different probe.
