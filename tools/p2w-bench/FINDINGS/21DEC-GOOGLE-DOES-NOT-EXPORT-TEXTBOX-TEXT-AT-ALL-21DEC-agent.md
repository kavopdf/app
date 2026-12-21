# 21 Dec — Google does not export the text of a `wps:txbx` drawing, rotated or not

**Row:** `regression:05_round_company_seal_curved_text` (pending row 1, `pending.py`).
**Attempt 1 of 5. Reverted. Engine back at HEAD (`bd92cc904b0c3beb`).**

## What was measured before the change

`probe-docx.sh 05_round_company_seal_curved_text --docx <HEAD build>` — one document, Google, one
Drive round trip, 18 s:

    GOOGLE   36/42 FAIL
      04_chars_missing             source=0        render=86
      13_text_colours              source=5        render=4
      17_matched_runs              source=83       render=20
      45_char_accuracy             source=100      render=91
      59_shape_anchor              source=63       render=0
      60_text_column_right_edge    source=0        render=1

The .docx byte-matches the store's record (`word/document.xml` sha256 `ece5b4a8…`, restamped
20 Dec), so 36/42 is true of the build in the tree and needed no re-measure.

## What the export actually contains

The source PDF carries the seal's ring as **text**: 92 spans, 69 of them one character each at
7.0 pt (`S`,`R`,`I`,`V`,…). The Google export of our build carries **70 images** and **one**
vector drawing on the page, and no ring text span at all. `05` emits the ring as 70 anchored
`wps:wsp` text boxes, one per character, each with its own `<a:xfrm rot>` — the construct the
`ringW` comment in `DocxWriter` records as measured at 41/43.

## The experiment

Hypothesis: the angle is what makes Google rasterise the box. Test: emit the same 70 ring boxes
with the angle forced to 0 (upright), everything else identical.

    python3 … -Dp2w.ringAngle=upright → ConvertOne → probe-docx.sh --docx <upright build>

    GOOGLE   35/42 FAIL
      04_chars_missing             source=0        render=86
      13_text_colours              source=5        render=4
      17_matched_runs              source=83       render=20
      35_rotation                  source=57       render=0     <- NEW
      45_char_accuracy             source=100      render=91
      59_shape_anchor              source=63       render=0
      60_text_column_right_edge    source=0        render=1

## What it proves

**Refuted.** With the angle gone the ring text is still absent from the export: `17_matched_runs`
stays 83 → 20, `59_shape_anchor` stays 63 → 0, `04_chars_missing` stays `render=86`, and the
export still carries 70 images. The only change is a new failure (`35_rotation` 57 → 0) — the
document gets worse, 36/42 → 35/42.

So the angle is not the cause. **Google does not export the text of a `wps:txbx` drawing at all.**
A text box becomes an image in the exported PDF whether it is turned or upright.

## What that means for this row, and for every row like it

`04_chars_missing`, `17_matched_runs`, `45_char_accuracy` and `59_shape_anchor` are text and
geometry checks over the export. A character that lives inside a floating drawing cannot satisfy
any of them, whatever the engine writes inside the box. `05`'s 69 ring characters are exactly
that, and the seal's circle and inner label are drawings too.

The two constructs that would put those characters back into exported text are both already
measured as unusable here: `w:framePr` (Google ignores the position — the words come out at the
left margin, recorded in `DocxWriter`) and body paragraphs (they cannot follow an arc).

**So this row is not closeable by a construct Google honours while the ring is drawn as an arc.**
That is not a reason to exempt it or to loosen a check. It is the reason the next attempt on this
row must be a different question: whether the ring's 69 characters can be carried as *inline text*
in addition to the drawn arc — a searchable layer the export keeps — without adding characters the
source does not have (`05_chars_extra`). That is attempt 2's job and it is not measured yet.

## Reversal condition

If a build is found whose Google export contains the ring characters as text spans, this finding
is wrong and the construct in that build is the answer. The check is one command: export, then
`page.get_text("dict")` for spans of size < 9 below y = 520.

## How big the class is (measured, this run)

A scan of the Google store (`benchmarks/gverify/*.json`, the `failed` list of every record):

    documents failing at least 3 of {04_chars_missing, 17_matched_runs, 45_char_accuracy, 59_shape_anchor}
        **41 of 244**
    the four checks across the corpus
        59_shape_anchor   78 documents
        04_chars_missing  61
        17_matched_runs   53
        45_char_accuracy  45

`59_shape_anchor` is the second-largest failing check in the corpus after `18_displacement` (217), and
the 41 documents above include the stamps, the seals, the forms, the equations and the trifold.

**This is not a claim that all 41 have the same cause.** The mechanism is proved for `05` only: its
ring is 69 characters the export does not carry, and the angle is not why. The other 40 need their
own export read before anyone says they are the same defect.

## Attempt 2 — the box-width lever, also refuted

The `ringW` comment records the one parameter that had ever changed whether Google keeps the ring
text: `length + 1.5 em` lost 12 of 83 matched runs (71/83) and `length + 0.6 em` lost none (41/43).
That is the lever to test, because it is the only measurement in the file that ever showed the ring
text surviving the export at all.

    ringW = max(length, 2) + size * 1.5   →  ConvertOne  →  probe-docx.sh --docx

    GOOGLE   36/42 FAIL      (identical to HEAD, to the digit)
      04_chars_missing  render=86    17_matched_runs  83 -> 20
      59_shape_anchor   63 -> 0      45_char_accuracy  100 -> 91

So the width does not restore the text either. Two parameters that both once moved this document —
the angle and the width — now move nothing, which says the change since 15 Nov is not in the ring
construct's own parameters but in how the drawing reaches the export.

**What attempt 3 should test:** whether Google exports text from a `v:shape` (VML) text box at all,
by building one document whose ring is VML rather than `wps:wsp`. If VML text survives the export,
the construct is the answer for all 41 documents in the class; if it does not, the class is closed by
the renderer and the only route left is an inline text layer, which then has to be measured against
`05_chars_extra` before it can be kept.
