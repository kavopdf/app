# 27 DEC — `defect-group-big:column` attempt 5/10: the substituted-face guard's widest-line
# pair was missing only because of the 10 pt y window

**Run:** fixer, 27 Dec 05:20 IST slot · **Row:** `defect-group-big:column` (4/10 -> 5/10) ·
**Outcome: KEPT** · **engine unchanged** `a2bf1e37da63c69e` (a check-side change, no .docx byte
moved) · `regress.py --check` PASS · txt gate PASS.

## The measurement that came first

`60_text_column_right_edge` failed on 55 of 244 Google records, and every one of those documents
also failed `18_displacement`. The 7 that fail EXACTLY those two:

    301_lab_report_panel, 302_radiology_report, 365_recipe_card, 381_incident_report_timeline,
    balance-sheet-two-columns-of-figures, boq-tender-bill-of-quantities,
    question-paper-marks-right-margin

Their Google-rendered PDFs were exported from the tree's `.docx` (release `p2w-col60pair-27dec`,
Drive upload -> convert -> export) and `verify_google.py` run with `P2W_DBG60=1`:

    301  DBG60 rs=478.29 rg=415.82 slack=30.29 gcol=27 declared=[dejavusans, dejavusansmono, dejavuserif]
         DBG60 face=Verdana-Bold n=3 med=1.006 lo=0.999 hi=1.006
         DBG60 face=Verdana      n=4 med=1.015 lo=1.004 hi=1.015
         DBG60 face=ArialMT/Verdana n=1 med=1.061

The guard's own evidence is there — the lines ARE a substituted face (the .docx declares
DejaVuSerif, Google's export draws Verdana/ArialMT) and the ratio groups are built — and the guard
still returned False at `if not hit:` because **the widest source line has no pair**: its render
twin sits 23.27 pt lower (the document's lines are displaced, 18_displacement) and the pairing
window is `abs(sb[1] - b[1]) <= 10`.

**The independent control, same `.docx`:** LibreOffice, which HAS DejaVu Serif, passes
`60_text_column_right_edge` on `381_incident_report_timeline` (46/47, only 18_displacement) and on
`365_recipe_card` (41/42, only 18_displacement). The column did not move; the typeface did.

## The change

`tools/p2w-bench/verify_google.py`, inside `_subst_explains`, after `hit = [...]`:

* when `hit` is empty, the widest source line is paired with the one render line in the column that
  carries the same text key `_key(...)`, **only when** the source key occurs exactly once on the
  page (`len(smap[k]) == 1`) and the render key exactly once in the column (`len(gsame) == 1`);
* the pair is added to `pairs` and to `by_face` so the widest line's face group is the one it is
  predicted from.

Nothing else in the guard moves: `sub >= 0.8 * len(gcol)`, `>= 3` pairs, the per-face median
ratio, `abs(r0 - med) <= SUBST_SPREAD`, and `rg >= predicted - RIGHT_UNDERRUN - slack` are the same
conditions they were. A repeated line (a `Total`, a row label) still convicts, because the
uniqueness test refuses to fire.

## Measured, full corpus, both directions

The 55 documents that failed 60 were re-measured in Google through `gcheck.py`
(release `p2w-col60pair-27dec`, suffix `col60p27`, **55 of 55 measured**, 0 not measured):

| document | Google HEAD | after | gained |
|---|---:|---:|---|
| 343_air_waybill | 39/42 | **40/42** | 60_text_column_right_edge |
| 365_recipe_card | 40/42 | **41/42** | 60_text_column_right_edge |
| 381_incident_report_timeline | 45/47 | **46/47** | 60_text_column_right_edge |

* 3 documents gained a check, **0 documents lost a check** (name-set diff of every one of the 55
  records against HEAD).
* `60_text_column_right_edge` failures: **55 -> 52** of 244.
* Google clean **28 of 244** (unchanged — none of the three is near clean), LibreOffice clean
  75 of 244, refusals 0 / 0.
* `regress.py --check` PASS; txt gate PASS; the LO records were re-measured by gcheck and no LO
  verdict changed (0 of 55).

## Falsified, not silenced

The check still convicts a genuinely narrower column: `prove_checks.mut_column_narrow` applied to
381's Google export (column 28 % narrower, left edges kept) reads

    381_incident_report_timeline.pdf   41/47 FAIL
        60_text_column_right_edge    source=0   render=1

and 52 of the 55 documents still fail it. What changed is one class of false positive: the widest
line was unpaired because the document's lines are displaced, not because the column moved.

## What this does not do

`defect-group-big:column` is still open (5 of 10 attempts). 52 documents still fail
`60_text_column_right_edge`, and the two `over` cases in the probe set
(`balance-sheet-two-columns-of-figures`, `question-paper-marks-right-margin`) are not this change:
their `rg` is set by a line filed into the wrong column (a centred header whose source twin carries
a NUL glyph; a numbered line whose tab collapses to U+200B), which is the 18_displacement family.
