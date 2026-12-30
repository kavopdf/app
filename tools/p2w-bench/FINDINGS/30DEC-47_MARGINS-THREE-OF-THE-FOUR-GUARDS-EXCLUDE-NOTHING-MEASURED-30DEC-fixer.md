# 30 DEC (fixer) — `47_margins` attempt 4: three of the four lead-tab guards exclude NO document (measured)

Stage C. Google clean 39 of 244, LibreOffice 76 of 244, refused 0/0. Engine `5ff76e96bfc1f1db`.
The lead-tab arm (attempt 3, commit a08bc71f1) landed and moved 7 of 244 `word/document.xml`.

## The question

Attempt 3's write-up says: "18 further documents had a first-run-with-spaces paragraph but were
excluded by the existing guards (`!ctx.inColumn`, `p.align == 0`, `tickStopTw < 0`,
`r.x >= pen + floor`)". That was a screen, not a measurement. Which guard actually holds those 18?

## What was measured (each: edit -> build-engine.sh -> corpus-convert --ensure -j 6 (244/244) ->
corpus-changed.py --list)

| probe | edit | docxml moved |
|---|---|---:|
| 1 | drop `!ctx.inColumn`; tab pos cell-relative `(r.x - ctx.cellLeftPt)*TWIPS` when inColumn | **0 of 244** |
| 2 | drop `p.align == 0` (allow centred / right-aligned paragraphs) | **0 of 244** |
| 3 | drop the `i == 0` floor `max(1f, r.sizePt)` (require only `r.x > 0`) | **0 of 244** |

Every probe was reverted; the engine is back on `5ff76e96bfc1f1db` and the corpus re-converted on it.
Attempt 4 is recorded in ATTEMPTS.json (`47_margins`, 4 attempts, reverted).

## What it proves

No flow paragraph in the corpus reaches the lead-tab block through those three guards: releasing any
of them changes not one byte of any of the 244 .docx files. So none of the 18 documents is excluded
by `inColumn`, by alignment, or by the floor.

The only guard not probed is `tickStopTw < 0`: the block writes ONE `<w:tabs>` element, and the tick
stop owns it (`if (tickStopTw >= 0) ... else if (leadTabTw >= 0)`). Releasing that guard needs the
two stops merged into one `<w:tabs>` - a different edit, not a one-line guard change.

So the next run that wants those 18 documents has to:
1. confirm the 18 exist at all on this engine (the attempt-3 sentence is a screen, and the three
   cheapest guards are now measured to exclude nothing), and
2. if they do, merge the tick stop and the lead tab into one `<w:tabs>` and measure that arm.

Do not re-run probes 1-3: they are measured zero.
