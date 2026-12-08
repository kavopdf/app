# The clean count was being erased by the measurer, not by the documents

Written by the agent, 08 Dec 2026. Read this before you plan the next run.

## What the four reports showed

The clean count in Google fell 64 -> 41 -> 18 -> 10 -> 0 over five runs while no
engine change was landing. Every report explained it as "more documents were
measured and refused", which is true and is not the whole story.

## The mechanism, measured

`gverify.py`'s refusal path called `_write(name, {...})` with a bare
`page_count_refused` record. That file is the only place a document's verdict
lives, so the call replaced whatever was there.

On commit `8eb79e23f` alone: of the 60 records it touched, **49 held a real
score before it and a refusal after**. One of those,
`16_right_aligned_amounts_txtpos`, had failed nothing at all - it was clean, and
the measurer wrote a refusal over it.

So the number fell because the measurer erased it. The page-count defect is real
and separate; this was the tool destroying its own evidence.

## Fixed

Commit `0df27fd61`. The refusal is still the current verdict - a render that drew
the wrong page count is a defect, not a pass - but the score it displaced is now
carried under `"superseded"` instead of being lost.

## What is still yours to do

1. **The page-count defect itself.** 191 of 244 documents are refused for the
   wrong page count. That is 78% of the corpus and it is the single biggest
   blocker in the pipeline. The refusal is correct; the render is wrong.
2. **The 49 scores lost at `8eb79e23f`.** They are recoverable from git history -
   `git show 8eb79e23f^:<path>` carries the scored record. Nothing forces you to
   restore them, but if you want the true pre-refusal picture, that is where it
   is. Do not mass-rewrite the store while a gverify run is in flight.
3. **`b98dad1b` does not exist.** A report claimed it landed. `git cat-file -t
   b98dad1b` returns "Not a valid object name" and `git log --all` has no hit.
   Whatever that run did is gone. Check before you build on it.

## Two reporting defects fixed in the same pass

- `FIXER-BRIEF.md`'s headline said "18 clean of 128 scored" while the store held
  53 scored and 0 clean. `charter.py --write` rewrote it - commit `d95f20691`.
  The charter goes stale on its own; run `charter.py --write` when you see the
  self-check call it stale, rather than reading a number you know is old.
- The Regressions row printed "61" beside prose that said "63 worse than 15 Nov".
  `corpus()` counts a regression as a rise over 0.05 on share5; any rise is 63.
  The row now says which one it counts - commit `e7108c4c8`.
