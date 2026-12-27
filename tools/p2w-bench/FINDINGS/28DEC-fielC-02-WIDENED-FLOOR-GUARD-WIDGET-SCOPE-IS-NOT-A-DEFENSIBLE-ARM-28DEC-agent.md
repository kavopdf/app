# 28 DEC — `defect-group-big:field` (6/10): is the FLOOR-GUARD widget scope widened to every widget-carrying document a defensible next arm? NO

Read-only audit by a sub-agent (28 Dec 2026, fixer slot 04:22 IST), on a depth-1 clone of
`kavopdf/app` at HEAD `c498455`. Nothing edited, nothing built, nothing uploaded.

## Verdict

**Not a defensible arm.** No file measures the exact pair (widened scope + floor guard), but both
halves are closed and the guard half is provably inert where it was credited.

## The code lines it would change (DocxWriter.java at HEAD)

* `:361` `widgetAuto()` — drop `&& docSourcePages == 1`.
* `:366-367` hoist `boxTw` above `if (!auto)`; entry condition becomes
  `if (!auto || (widgetAuto() && (long) beforeTw + lineTw < boxTw))`.
* The ascent branch `:416` then fires on the 9-page form; `autoFlowLines()` `:357` turning true
  disables the four `!autoFlowLines()` gates at `:2788`, `:2837`, `:3227`, `:3291`.

## Population

3 of 244 documents carry a PDF widget: `601_fillable_admission_form` (11 widgets / 1 page),
`checkbox-acroform-08` (13 / 1), `Account_Opening_Form_Fillable_filled` (352 / 9). But the 15 Dec
census `tools/p2w-bench/floored-line-narrowing-set.csv` lists **only**
`Account_Opening_Form_Fillable_filled` (41 floored paragraphs, 7 pitches, 1054 tw surplus) —
601 and checkbox have **zero** floored paragraphs, so the guard is a no-op on both one-sheet
documents. Blast radius: **1 of 244**, identical to attempt 6's widening alone.

## The guard finding is self-contradictory

`FINDINGS/28DEC-FIELD-FLOOR-GUARD-VARIANT-PAYS-NO-SHARE5-WHERE-ASCENT-PAYS-0-61-28DEC-fixer.md`
reports the same `word/document.xml` hashes as attempt 4 (`62385b2d` / `8fde38c6`) yet share@5
0.00 / 0.32 where attempt 4 measured 1.86 / 0.84 for those bytes. With zero floored paragraphs the
guard cannot change those bytes, so "no share@5 cost" is unsupported. Its branch
(`attempt5-floor-guard-28dec`, `5a108802d`) is unpushed and absent from the clone, and its else
path was the plain auto box, not HEAD's ascent box.

## What attempt 6 already proved on the only document in scope

`Account_Opening_Form_Fillable_filled` (Google 24/47, 23 failed; LO 28/47) moved 51_field_values
112 -> 116, med_dy -50.6 -> -8.7 pt, pitch 12.8 -> 13.8 — closing no check while Google went
24/47 -> 23/47, losing `25_invisible_text`. The widened floor guard inherits that -1 and touches
only 41 of the document's paragraphs.

## Already measured elsewhere

Floored paragraph -> exact in an auto scope: `17DEC-THE-GOOGLE-LEG...` variant D — **worse**
(bank-statement 172 words over; eq-matrix-05 back to 2 pages).

**Verdict: DUPLICATE/REFUTED — do not spend a field attempt on it.**
