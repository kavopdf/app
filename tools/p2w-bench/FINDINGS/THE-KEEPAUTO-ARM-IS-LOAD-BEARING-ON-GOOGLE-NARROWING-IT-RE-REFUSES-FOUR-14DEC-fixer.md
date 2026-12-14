# The keepAuto arm is LOAD-BEARING on the Google leg — narrowing it re-refuses four documents

**14 Dec 2026, fixer slot 23:00 IST · Stage A (Google refused 15, LibreOffice refused 6) ·
row taken: `regression:350_question_paper`, attempt 1 of 5**

Everything below is measured this run. Nothing is inferred from code.

## 1. The regression, bisected to a commit rather than guessed

`pending.py` row 1 said `350_question_paper` was better on 15 Nov and a commit since then made it
worse: `share5 0.11 -> 58.96`. `git bisect` between `960b50a46` (15 Nov) and HEAD, rebuilding the
engine and running `measure1.py 350_question_paper` at every step, 13 steps:

    e46dc8b21  2026-12-10 01:11  "the page-count lever LANDS - 7 of 8 documents stop being refused
                                  in Google"      -> share5 0.11 becomes 58.96

Ablation on today's tree, same instrument: default **58.96**, `-Dp2w.keepauto=0` **0.38**,
`-Dp2w.autoreserve=96` **58.96**, both **0.38**. The `keepAuto` arm owns the whole of it.

That commit's own autoreserve comment claims: *"Every document it touches is already
page_count_refused in Google, so no document that passes today can be moved by it."* Measured, the
claim is false — `350_question_paper` is **not** refused in Google (39/42, correct page count).

## 2. The narrowing that looked right, and measured better on the LibreOffice leg

The construct exists to give back Google's line-box excess. `-Dp2w.debugFlow=1`, one conversion
each, this engine:

    document                                  exact  extra  budget   auto  Google
    350_question_paper                        16755  12494   16836  19632  correct
    bus-timetable-station-left-times-right    16159   1299   16836  13935  CLEARED
    price-list-2col-dense-right-aligned       16215    933   16836  15231  CLEARED
    363_warranty_card                         15681   2985   16836  16465  CLEARED
    59_landscape_mixed_portrait               16117   3302   16836  16313  CLEARED
    price-list-right-aligned-amounts          16056   1077   16836  16187  CLEARED
    302_radiology_report                      15445   3820   16836  16546  correct

350's modelled excess is 12494 twips - three quarters of the sheet - against 933-3302 for every
page the construct clears. On that reading the construct was re-pitching a page the model had
simply failed to model, and keeping it only where the excess is under half the sheet fixed it.

Measured against a clean `corpus-convert.py --force` HEAD build (not the stale `p2w/out` cache,
which is why a first diff of this same change read 41 documents instead of 4):

    word/document.xml changes on            4 of 244 documents
    LibreOffice pixel, rank.py, 243 scored:  239 identical, 4 better, 0 worse
      product-catalogue-code-left-price-right   70.44 -> 0.47   (-69.97)
      350_question_paper                        58.96 -> 0.38   (-58.58)
      bank-statement-horizontal-rules-only      47.74 -> 0.10   (-47.64)
      journal-2col-with-footnotes               45.94 -> 6.31   (-39.63)
    LibreOffice page counts on all 4:  1/1, 1/1, 1/1, 1/1 - no new refusal
    regress.py --check: PASS
    txt leg: "no document worse than baseline"

It was committed (`f4fba2ddf`) and pushed.

## 3. Then it was put in front of Google, with a control, and it is wrong

`regress.py` printed `google-leg : BLIND` on that commit - the store was not on the tree engine, so
its PASS covered the LibreOffice leg only. `gpage-local.py`, four arm uploads and four HEAD-control
uploads in the same batch, unique names, exports kept:

| document | source | HEAD in Google | the narrowing in Google |
|:--|--:|--:|--:|
| `350_question_paper` | 1 | **1** | **2** |
| `bank-statement-horizontal-rules-only` | 1 | **1** | **2** |
| `journal-2col-with-footnotes` | 1 | **1** | **2** |
| `product-catalogue-code-left-price-right` | 1 | **1** | **3** |

**Four documents that Google renders correctly today become page-count refused.** Google refused
15 -> 19. The change is a Google regression and cannot land, whatever it does to the pixel measure.

## 4. Why, and what it costs to know

Google does not implement `lineRule="exact"`; it lays its own box and charges `w:before` on top of
it. The auto construct moves the pitch out of `w:before` and into `w:line`, so Google lays one box
per line instead of a box plus the whole pitch. On these four pages that saving is the entire
difference between one sheet and two. The model's "excess 12494" on `350_question_paper` was not a
modelling failure at all - **it was right**, and the construct was correctly paying it.

So the trade is not a threshold to find. It is the construct itself:

    keep the auto construct   ->  Google page count correct, LibreOffice pitch destroyed (58.96)
    drop it                   ->  LibreOffice pitch correct (0.38), Google page count broken (2-3)

This is the same wall `13DEC-THE-AUTO-LINE-BOX-CLEARS-GOOGLE-AND-THE-PIXEL-MEASURE-FORBIDS-IT`
reached from the other side. This run reached it from the LibreOffice side and the answer is the
same: **the arm is load-bearing on the primary leg and its pixel cost on 350 is the price of the
page count.** No run should spend another slot trying to narrow it on the excess, the sheet budget
or the reserve - all three are measured here and none of them separates the two populations,
because there are not two populations: it is one construct doing one job.

## 5. What would overturn this

* A construct that makes Google lay the page's own pitch AND is honoured by Google - the pitch has
  to be carried in `w:line` under `rule="auto"` at a value that yields the page's pitch for the face
  Google substitutes. That is the per-face ratio problem (`LINE-HEIGHT-IS-PER-FACE-AND-NEITHER-
  RENDERER-AGREES-14DEC-agent.md`), not a scoping problem, and it is the only route left here.
* A measurement that shows `350_question_paper`'s 58.96 is not caused by the construct. Refuted
  three ways above.

## 6. Numbers for the report

    Google refused        15   (unchanged - the arm was reverted)
    LibreOffice refused    6   (unchanged)
    Google clean          13 of 244
    documents the arm moved        4
    documents it would have re-refused in Google  4  -> not landed
    rows closed            0
    attempts               1  (regression:350_question_paper, reverted)
