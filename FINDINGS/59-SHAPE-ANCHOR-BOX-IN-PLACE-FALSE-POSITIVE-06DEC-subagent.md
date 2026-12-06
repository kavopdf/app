# 59_shape_anchor: the two known false positives, reproduced on live Google renders - a patch is measured, and it moves NO document to clean

**06 Dec 2026 · relay fixer slot 18:18 IST · measurement by a sub-agent, read and recorded by the fixer ·
NOT LANDED · engine `ebbffd9f8191d9ca` (no engine change)**

## What this is

The brief and `FINDINGS/DOCS-ROOT-CAUSES-24NOV.md:747-780` both record that two documents are convicted by
`_box_moved` although their outline never moved: the shape that satisfies the test is the source box, in the
source box's own place. This run re-measured that on fresh Google exports and wrote the smallest change that
acquits them.

## The mechanism, confirmed on the live render

`_box_moved(a, gshapes, sshapes)` (`tools/p2w-bench/verify_google.py:2541`) asks only whether a shape of the
source box's size class still exists **somewhere** on the page. On a page whose outline never moved, the
shape it finds is the source's own box, at the source's own corners - and the answer "the outline moved" is
returned for an outline standing still.

| document | source box | the render's shape that satisfied `_box_moved` | distance |
|:--|:--|:--|--:|
| `324_loan_amortisation_schedule` | `[0.00, 0.00, 595.28, 30.00]` | `[-0.37, -0.38, 595.88, 30.37]` | 0.60 pt |
| `bank-statement-5-pages` | `[0.00, 39.69, 595.28, 65.69]` | `[-0.37, 39.31, 595.88, 66.31]` | 0.62 pt |

Both were scored `moved`, `hard_out += 1`, and `hard_out` has no budget, so one such run fails the page.

## The change (written, measured, NOT committed)

A new `_box_in_place(a, gshapes)` helper, called first inside `_box_moved`: if the render holds a shape of the
source box's size class that sits within `ANCHOR_RECT_TOL` of all four of the source's corners - i.e. one
`_same_box` already accepts as the same box - the box did not move, and the run is not evidence for the
check. 42 lines added, 0 deleted, `verify_google.py` only. The change can only turn `_box_moved` True ->
False, so it cannot create a conviction.

## What it is worth: nothing, by the only test the charter sets

Measured over all 55 documents the store fails `59_shape_anchor` on, against the same exports:

| | documents |
|:--|--:|
| 59 verdict improved | **2** (`324_loan_amortisation_schedule`, `bank-statement-5-pages`) |
| 59 verdict unchanged | 53 |
| 59 verdict made worse | **0** |

**And 0 documents become CLEAN.** Both acquitted documents still fail other checks (`18_displacement`,
`27_text_off_page`; plus `25_invisible_text`, `44_header_footer` for `bank-statement-5-pages`). By the brief's
own question - *if this works, which documents become CLEAN?* - the answer is none, so this is not a fix and
it is not landed. It is recorded so the next run does not re-derive it.

## The limits of this measurement, stated plainly

- The sub-agent's mutation tests could not reproduce the documented `break59.py` M1 verdict (that file is not
  in the repository or its history); its own reconstruction of M1 passes before and after. Two mutations it
  built itself - nine cell rects shifted 40 pt with the text unmoved - still FAIL before and after, so the
  genuine "outline slid, text stayed" construct is still convicted.
- The passing-document control arm is half-measured: 78 store-clean documents were exported and 59 of them
  scored unpatched; the after-arm did not run. The "no passing document fails" claim therefore rests on the
  monotonicity of the change plus 53 unchanged failing documents, not on a completed 79-document pass.
- `315_gazette_notification` did not export (Drive read timeout) and is in neither arm.

## What would make this worth landing

A document that fails `59_shape_anchor` and nothing else. `benchmarks/DOCS-RANKING-GOOGLE.md` had 33 documents
one check from clean on 04 Dec; if one of them is a 59, this patch finishes it outright, and then it is a fix
rather than a charge removed from a document that fails anyway.
