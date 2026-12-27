# 27 DEC — `defect-group-big:column` attempt 7/10: a two-pair face group is evidence when the two
# pairs agree — clears `60_text_column_right_edge` on 3 documents, 0 lost

**Run:** fixer, 27 Dec 10:xx IST slot · **Row:** `defect-group-big:column` (6/10 -> 7/10) ·
**Outcome: KEPT** · **engine unchanged** `dc5072e4a11656a6` (a check-side change, no .docx byte
moved) · `regress.py --check` PASS · txt gate PASS.

## What attempt 6 left

45 documents still fail `60_text_column_right_edge` in Google; 17 of them fail it in Google only
(LibreOffice passes 60 — the independent control that the column did not move). Attempt 6's guard
now pairs a displaced document's lines by unique key; the refusals that remain sit at three places
inside `_subst_explains` (measured with `P2W_DBG60=1` on the Google exports of the tree's .docx):

    gcol < 3                     04_stamp_180deg_upside_down (gcol=2)
    len(grp) < 3                 301, 326, 373, 350, 405  — the widest line's own FACE group
    hit-fallback: 0 (kg_n=0)     318, 322, magazine-2col, policy-2col, script-gujarati-04,
                                 14_stamp_chars_positioned_td, 311 (2nd column)
    med >= SUBST_RATIO           383 (med 0.976), script-gujarati-04 (1.001), 14 (1.000)
    gcol has no 3 lines / over   the rest

The second line is this attempt's target. On 301 / 326 / 373 the substitution is proven — the
widest line is drawn in ArialMT where the .docx declares DejaVuSerif, `sub >= 0.8*len(gcol)`
passes, and the widest line's face group IS the substitution:

    301  ArialMT n=2   ratios 0.857 / 0.857
    326  ArialMT n=2   ratios 0.857 / 0.859
    373  ArialMT n=2   ratios 0.839 / 0.854

The guard refused them at `if len(grp) < 3` — for the SIZE of the group, not for anything about
the column. LibreOffice, which has the declared face, passes 60 on all three.

## The change

`tools/p2w-bench/verify_google.py`, inside `_subst_explains` only:

* the per-face floor becomes `len(grp) < 2`;
* **and a two-pair group must agree with itself**: `rr[1] - rr[0] <= SUBST_SPREAD`, with the
  ratio taken as the midpoint `0.5*(rr[0]+rr[1])`. Without that, `med = rr[len(rr)//2]` on n=2 is
  the LARGER of the two ratios, so `abs(r0 - med)` is 0 by construction whenever the widest line
  is the larger one and `predicted` collapses onto the render's own edge — the guard would clear
  any two-pair group however far its second pair is. A sub-agent review (27 Dec) found exactly
  that degeneracy and this form is its fix. n >= 3 keeps the median exactly as before.

Nothing else changes: `len(gcol) >= 3`, `len(pairs) >= 3`, `sub >= 0.8*len(gcol)`,
`med < SUBST_RATIO`, `abs(r0 - med) <= SUBST_SPREAD`, the predicted-edge test.

## Measured, both renderers, all 45 documents that can move

The guard only runs when the under-test fires, so a document that passes 60 cannot move; the
population that can move is exactly the 45 Google documents failing 60.

* **Control first**: HEAD's `verify_google.py` over the 45 Google exports of the tree's .docx
  reproduces the stored `benchmarks/gverify/*.json` failed lists **exactly — 45 of 45, 0
  mismatches**; the same control on 35 LibreOffice renders: 35 of 35, 0 mismatches.
* **After**: exactly three verdicts change, all gains, 0 lost:

    | document | Google before -> after | gained |
    |---|---:|---|
    | 301_lab_report_panel | 45/47 -> **46/47** | 60_text_column_right_edge |
    | 326_itr_computation | 44/47 -> **45/47** | 60_text_column_right_edge |
    | 373_leave_application_form | 44/47 -> **45/47** | 60_text_column_right_edge |

* `60_text_column_right_edge` failures in Google: **45 -> 42** of 244.
* **LibreOffice: 0 of the 35 LO documents failing 60 changed** (re-rendered with soffice and
  re-scored with the changed check) — the guard does not fire where the declared face is present.
* Google clean **28 of 244** (unchanged — all three also fail `18_displacement`), LibreOffice
  clean 75 of 244, refusals 0 / 0.
* `regress.py --check` PASS; txt gate PASS (244 documents, 0 worse).

## Falsified, not silenced

* `len(grp) == 1` (350_question_paper Arial-ItalicMT n=1, 405_sheet_music_lyrics Arial-BoldMT
  n=1) was measured as a variant and **refuted**: it clears 350/405 but it also fires where the
  guard has no evidence at all — 301 dropped to 41/42, 318 to 34/42, 383 to 36/42,
  script-gujarati-04 to 32/42. A single line's own ratio predicts its own edge: unfalsifiable.
* The `hit-fallback: 0` refusals are a different situation: `kg_n = 0` — the widest source
  line's text key does not occur in the render column at all (re-broken or in another column), so
  there is nothing to pair. Not touched.
* `med >= SUBST_RATIO` refusals (383 med 0.976, script-gujarati-04 1.001, 14 1.000) say the render
  is NOT narrower — the shortfall is not a substitution there. Not touched.

## What this does not do

`defect-group-big:column` is still open (7 of 10 attempts). No document becomes clean: all three
also fail `18_displacement`.

## The restamp this owes

`verify_google.py` is hashed into `checks_stamp`, so every Google record measured under the old
check code reads stale by check. The 45 documents that can move were re-collected on the new check
code in this run; the remaining 199 Google records are restamped in the same run through Drive
(release `p2w-restamp7-27dec`, suffix `restamp7a`).
