# 28 DEC — the FLOOR-GUARD lead for `defect-group-big:field` is self-contradictory and is withdrawn

Fixer slot, 28 Dec 2026 (claimed 04:22 IST). Read-only record correction; no engine change.

## The claim under review

`FINDINGS/28DEC-FIELD-FLOOR-GUARD-VARIANT-PAYS-NO-SHARE5-WHERE-ASCENT-PAYS-0-61-28DEC-fixer.md`
says the floor-guard variant of the widget scope (take the exact spacing branch when
`beforeTw + lineTw < boxTw`, else the plain auto box; `autoWidgetScope()` = `LINE_MODE == 0 &&
docWidgets > 0 && docSourcePages == 1`) clears both form documents in Google at LO share@5
**0.00 / 0.32**, with "no debt to justify", and is the lead for paying down the 0.61 that the
landed ASCENT box (attempt 5) costs on `601_fillable_admission_form`.

## The contradiction

The same finding records the bytes the variant emits (line 25):

    601_fillable_admission_form  3d345e0f -> 62385b2d
    checkbox-acroform-08         b73ace93 -> 8fde38c6

`FINDINGS/27DEC-FIELD-ATTEMPT-4-...-27DEC-fixer.md` (line 21) records the attempt-4 swap emitting
**exactly the same two hashes** — `62385b2d` and `8fde38c6` — and measuring LO share@5
**1.86 / 0.84** for them (line 41). Same `word/document.xml` bytes, same source, same renderer:
the share@5 cannot be both 1.86/0.84 and 0.00/0.32.

Two readings, and both refute the lead:

1. **The guard fires on some paragraph.** Then the bytes differ from attempt 4's and the two
   hashes in the finding are wrong — and no measurement of the guard's own bytes exists.
2. **The guard never fires on these documents** (the 15 Dec census
   `tools/p2w-bench/floored-line-narrowing-set.csv` lists `Account_Opening_Form_Fillable_filled`
   with 41 floored paragraphs and neither `601_fillable_admission_form` nor
   `checkbox-acroform-08` at all). Then the guard's output IS attempt 4's bytes and its share@5
   is attempt 4's 1.86 / 0.84 — the debt the finding claimed to pay is not paid.

The variant's own numbers are therefore not evidence, and the lead is **withdrawn**: do not spend a
`defect-group-big:field` attempt on the floor guard or on its widened form until those two bytes
are re-measured. The branch named in that finding (`attempt5-floor-guard-28dec`, `5a108802d`) was
never pushed and is not in this repository.

## What this does not change

The landed ASCENT box (attempt 5, engine `04d72245eaacb503`) stands: Google clean 30 of 244,
`601_fillable_admission_form` 42/42, LO 75, refused 0/0, `regress.py --check` PASS, its 0.61 debt
justified and frozen.

## Also checked this run (same question, widened form)

The widened floor guard (widget scope without the one-sheet term) was proposed as attempt 7's arm.
A read-only audit (sub-agent, 28 Dec) counted 3 of 244 documents carrying a widget
(`601_fillable_admission_form` 11, `checkbox-acroform-08` 13, `Account_Opening_Form_Fillable_filled`
352); the guard is a no-op on the two one-sheet documents (zero floored paragraphs), so the arm's
blast radius is 1 of 244 — `Account_Opening_Form_Fillable_filled`, the document attempt 6 already
widened onto and lost `25_invisible_text` on (Google 24/47 -> 23/47). Not taken.
