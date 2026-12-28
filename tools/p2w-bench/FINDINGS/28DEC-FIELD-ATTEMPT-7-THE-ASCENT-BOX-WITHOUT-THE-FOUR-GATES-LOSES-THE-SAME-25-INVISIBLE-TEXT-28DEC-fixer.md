# 28 DEC — `defect-group-big:field` attempt 7/10: the ascent box on the 9-page form WITHOUT the four `autoFlowLines()` gates — refuted, the gates were not the cost

**Verdict: REVERTED. The box itself costs `25_invisible_text`; the gate disable attempt 6 also
performed was not what lost it.**

## Why this arm existed

Attempt 6 (28 Dec, reverted) removed the one-sheet term from `DocxWriter.widgetAuto()`, i.e.
`LINE_MODE == 0 && docWidgets > 0 && docSourcePages == 1` became `LINE_MODE == 0 && docWidgets > 0`.
That ONE line did two things to `Account_Opening_Form_Fillable_filled` (9 pages, 352 widgets):

1. put the ascent box (`spacing()`'s `if (widgetAuto())` branch) on every paragraph of the document;
2. made `autoFlowLines()` true for the document, which switches OFF the four flow-fitting gates at
   `DocxWriter.java:2788`, `:2837`, `:3227`, `:3291` (all written `if (!autoFlowLines() && ...)`).

Attempt 6 lost `25_invisible_text` (Google 24/47 -> 23/47). Nothing in the record separated which of
the two halves did it, so this arm split them.

## The change (reverted)

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, four edits:

* new `widgetBox()` = `LINE_MODE == 0 && docWidgets > 0` — the BOX scope, every widget-carrying
  document;
* `autoFlowLines()` untouched — still `widgetAuto()`, the one-sheet form scope, so the four gates
  stay exactly as HEAD wrote them;
* `spacing()`'s ascent branch: `if (widgetAuto())` -> `if (widgetBox())`;
* the two flow `spacing(...)` call sites (`:6530`, `:7572`): `autoFlowLines() || ctx.autoPage` ->
  `autoFlowLines() || ctx.autoPage || widgetBox()`.

Population: three of 244 documents carry a widget — `601_fillable_admission_form` (11 widgets,
1 page), `checkbox-acroform-08` (13, 1 page), `Account_Opening_Form_Fillable_filled` (352, 9 pages).
The two one-sheet forms already take the ascent branch at HEAD through `widgetAuto()`, so the only
document that can move is the 9-page form. Measured, it is the only one that did.

## The measurement

Engine `65fef85635805ecc`; corpus 244/244 converted (two slices, the second 154 s);
`word/document.xml` against the store's `docxml`: **exactly 1 of 244 moved**
(`Account_Opening_Form_Fillable_filled` 36c80830 -> 8d11af75), the other 243 byte-identical to HEAD.

| | HEAD | arm |
|---|---:|---:|
| Google `Account_Opening_Form_Fillable_filled` | 24/47 | **23/47** |
| Google checks gained / lost | — | 0 / **`25_invisible_text`** |
| Google `med_dy` | -38.7 pt | **-10.3 pt** |
| Google `runs_matched` | 841 | 849 |
| LibreOffice | 28/47 | 28/47 (same 19-check failing list) |

Google release `p2w-fieldbox-28dec`, `gcheck.py --tag p2w-fieldbox-28dec --suffix fieldbox28
--stems Account_Opening_Form_Fillable_filled --jobs 1`, 1 of 1 scored, 0 refused.
LO: `gverify.py --lo Account_Opening_Form_Fillable_filled` — 28/47 before and after, nothing
gained, nothing lost.

## What attempt 7 proves

* The displacement gain is real and large (median dy -38.7 -> -10.3 pt, 8 more runs matched) and it
  is the BOX, not the gates: this arm keeps all four gates at their HEAD setting and gets the same
  Google check loss attempt 6 got.
* The `25_invisible_text` loss is therefore **the ascent box on this document**, not the
  `autoFlowLines()` gate disable. Attempt 6's finding blamed the widening as one thing; the two
  halves are now separated and the box is the half that costs.
* So no scope variant of the ascent box can land on the 9-page form: the box is what loses the
  check, and it loses it at full document scope (attempt 6) and at box-only scope (this arm).

## Revert

`DocxWriter.java` restored from HEAD; `benchmarks/gverify/Account_Opening_Form_Fillable_filled.json`
and `benchmarks/gverify-lo/Account_Opening_Form_Fillable_filled.json` restored from HEAD; engine
rebuilt at `2adf93eb9e144e04`; corpus reconverted 244/244 and all 244 `word/document.xml` hashes
verified equal to the store. Google clean 30 of 244, LibreOffice 75, refused 0/0.

Row: `defect-group-big:field` 7/10 attempts, 3 left.
