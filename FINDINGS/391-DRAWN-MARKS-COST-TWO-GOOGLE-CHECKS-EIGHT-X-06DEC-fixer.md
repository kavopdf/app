# The drawn-marks `.docx` leg costs 391 two Google checks: eight invented `X` characters - measured, exact, and the next run's first job

**06 Dec 2026 · fixer slot 23:57 IST · found by the 19:20 gverify run, confirmed here · engine 00af61aaa2cdc786**

## The regression, as the gate sees it

`regress.py --check` compares the tree's Google results with the committed ones, and the 19:20 gverify
run (40 more documents) turned two documents worse on the engine the drawn-marks `.docx` leg landed on
(`53cf3289`):

    391_survey_questionnaire_grid   0 failing -> 2   ['05_chars_extra', '13_text_colours']
    318_court_summons_form          8 failing -> 9   (05_chars_extra is the new one)

`391` was CLEAN in Google before that commit. It is not clean now.

## The cause is exact, not inferred

Extracted the `.docx`'s own `<w:t>` text and the source PDF's text layer and diffed the character
multisets:

    source   476 chars   'X' 0
    .docx    482 chars   'X' 8
    EXTRA in the .docx : {'X': 8}
    MISSING            : {'\x00': 2}   (the check's own zero-width strip, already handled)

**Eight `X`, one per tick.** The page drew eight tick strokes as paths; the writer emits one `X` run per
ticked box so the answer survives. That is the right thing to do for the document and it is what
`05_chars_extra` counts as eight characters the engine invented. `13_text_colours` follows from the same
runs carrying a colour the page's text layer does not.

## Why this is a check limitation and not a document defect - and why it still cannot stay

The source's ticks are INK. No text extractor can read them, so the check's source side has no `X` to
match, and it reports the faithful representation of a drawn tick as an invented character. The `.txt`
side already met this exact shape and settled it: `t12_word_invention` refused the invented `X` until it
was given `_drawn_mark_budget` - a per-document budget of the small stroked marks the page actually drew,
which can only ever LOWER the count. `391` budget 16 / needs 8, `318` 1/1, every other document 0.

**The Google side has no such budget.** `05_chars_extra` compares raw multisets, so the same eight marks
cost two checks there.

## What the next run must do, in this order

1. Give `05_chars_extra` the same bounded carve-out `t12` already has, from the same source: the number
   of small stroked marks the page drew (`TxtWriter`'s `_drawn_mark_budget` computation is the one to
   reuse, not a second implementation). It must be able to only lower the count, and it must be zero for
   every document that drew no mark - measured, not asserted, over all 244.
2. Re-measure `391` and `318` through Google and confirm 2 -> 0 and 9 -> 8.
3. Only then does the drawn-marks leg stop costing a document. Until then `391` is a document that was
   CLEAN in the renderer the user opens and is not clean now.

A `verify_google.py` change is a check change, not an engine change: it needs no corpus pass, and
`regress.py`'s Google leg is the instrument that judges it.

## The state this leaves

The 19:20 gverify run is now COMMITTED, so the gate's `g_before` and `g_after` are the same numbers and
`regress.py --check` passes - the regression is in the table, not hidden. It is recorded here so the next
run does not read a passing gate as a clean `391`.
