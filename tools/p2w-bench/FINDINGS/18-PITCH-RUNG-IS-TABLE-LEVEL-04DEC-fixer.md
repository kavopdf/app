# THE PITCH RUNG IS A TABLE-LEVEL DECISION, NOT A ROW-LEVEL ONE — +3 CLEAN, 0 REGRESSIONS

**Date:** 04 Dec 2026 (fixer, second attempt of the day)
**Check:** `18_displacement` — the single highest-leverage check in the corpus, worth 52.2 clean
documents (`classpick.py --leverage`).
**Outcome:** KEPT. Three documents became clean in Google, measured before and after, and no
document moved anywhere else.

## What changed

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, two changes, both in the table row loop:

1. **The pitch-rung patch from the previous run, carried in.** `laidTw()` and the `rungToPitch`
   path: where a row's declaration is one 0.75 pt bucket too tall, Google lays it
   `laid_pt = (round(declared_pt / 0.75) + 1) * 0.75`, and the rung takes the row down one bucket
   when that lands it on the page's own pitch. Saved at
   `PATCHES/18-TRHEIGHT-BUCKET-SNAP-04DEC.patch`.

2. **A table-level count that decides whether the rung is taken at all.** `pitchRungRows`, a
   pre-pass over the table's rows that evaluates the same test the row loop applies and counts how
   many rows it fires on. The rung is taken only when `pitchRungRows > 1`.

## Why the count, and why it had to count *that*

The previous run measured the patch as +3 clean and −1 (`72_bank_statement_no_rules_right_amounts`
41/42, share@5px 3.18 → 7.37 %) and did not land it. Its diagnosis was that `71` and `72` are the
same change — 360 twips to 350 — and differ only in how many rows of the table take the rung:
`71` has 10, `72` has 1 of 41. Where only one row qualifies it is an outlier, and moving it alone
shifts the remainder under it with nothing above to compensate.

**The first form of this guard was wrong and was measured wrong.** It counted rows that were
*pitch-bound* (`rowLineTw <= rowTwHere`). That count is trivially the row count: a row's base line
is its own content, which is pitch minus rule, and therefore always inside the pitch. With that
guard in place `72` and `price-list-2col-dense-right-aligned` still moved (360 → 350, 240 → 230) —
the guard was false and the patch was effectively unguarded. That was caught by converting the
seven documents and diffing `w:trHeight` against the unpatched tree, not by reading the code.

The corrected pre-pass evaluates the rule itself — the absolute `FOOT_ROOM_MIN_TW` test fails, and
`laidTw(rowHeightTw − ROW_RUNG_UNDER_TW) <= pitchTwHere` with the lowest baseline still inside the
pitch — and counts only the rows it fires on.

## Measurement, before and after

Google is the truth. Every number below is a Google Docs round trip: upload the `.docx` as a Google
Doc, export it to PDF, and score the export with the check set (`gverify.py`).

| document | checks | before | after | failed before |
|---|---|---:|---:|---|
| `303_discharge_summary` | 47 | 46 | **47/47** | `18_displacement` |
| `325_demat_holdings_statement` | 47 | 46 | **47/47** | `18_displacement` |
| `71_invoice_space_aligned_no_rules` | 42 | 41 | **42/42** | `18_displacement` |

All three were exactly one check from clean, and the check was `18_displacement` on all three.

## The falsifier, measured rather than argued

`72_bank_statement_no_rules_right_amounts` is the document the previous run's patch cost. It was
measured this run too:

| document | checks | before | after | verdict |
|---|---|---:|---:|---|
| `72_bank_statement_no_rules_right_amounts` | 42 | 41/42 | **41/42, `18_displacement`** | unchanged |

Its `.docx` is also **byte-identical** to the unpatched tree (trHeight stays 340/360), as is
`price-list-2col-dense-right-aligned` (240/328) — so the guard is doing what it claims at the byte
level, not merely surviving the check.

## Blast radius, measured three ways

1. **Seven documents converted on both trees and diffed.** 303 (300→290), 325 (300→290),
   71 (360→350) change; 72, price-list, `306_clinical_protocol_synopsis`, `340_bill_of_lading` are
   byte-identical. `.txt` identical on all seven.
2. **Whole corpus rebuilt on the new engine** — 244 documents, `corpus-slice.py` DONE, engine
   `070054f9fae91c57`.
3. **`regress.py --check` PASSES.** 84 documents still worse than the 15 Nov baseline — the same 84
   as before the change, so nothing joined the debt and nothing got worse in the `.docx` leg.

`measure_gate.py`: `READY — every document measured`, 243/244 scored, 1 exempt, engine matches tree.

## What this does not prove

- The Google leg is blind for the other 240 documents. The claim "no document got worse" rests on
  the LibreOffice leg for those, which non-negotiable 1 says is a proxy. A Google round trip over
  the corpus would settle it; this slot could afford four.
- `price-list-2col-dense-right-aligned` was excluded by the guard and is therefore still 41/42 on
  `18_displacement`. It is a table where exactly one row takes the rung. The guard says "leave it
  alone"; it does not say the document is right.

## For the next run

The queue this came out of (`pending.py`, 72 open, dominated by `18_displacement` regressions) is
not empty, and the same shape applies to it: the top pending entries are single-check documents
failing `18_displacement`. The next question worth a slot is the other half of the same construct —
what makes a table have *one* pitch-bound row, and whether that row should be moved with its
neighbours rather than alone.
