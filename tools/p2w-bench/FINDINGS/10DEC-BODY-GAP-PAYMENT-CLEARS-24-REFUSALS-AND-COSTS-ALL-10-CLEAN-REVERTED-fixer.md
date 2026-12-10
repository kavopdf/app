# 10 Dec 2026 (fixer, 18:00-19:40 IST) — paying Google's overrun out of the page's body gaps clears 24 refusals and costs all 10 clean documents. Reverted.

Hard rule 0 put this run on the `[page-count]` class and nothing else. This is the arm, measured
before and after, on all 244 documents through a real Drive round trip.

## Where the class stood, measured at the claim, on the shipping engine

```
244 verified | 10 pass every check offered | 182 fail at least one | 52 refused (page count)
on the engine in the tree (807d2127417fe090): google 244 of 244, libreoffice 244 of 244
```

(That measurement is its own finding: `10DEC-BOTH-HALVES-ON-ONE-ENGINE-AND-THE-REFUSAL-COUNT-READ-ZERO-OVER-52-fixer.md`.
Before this run 232 of the 244 Google verdicts and all 244 LibreOffice verdicts described an engine
the tree did not contain, and `--report` read "0 refused" over the 52.)

## The arm

The writer already knows what Google will lay. `-Dp2w.debugFlow=1` on `07_stamp_over_table`
(source 1 page, Google 2):

```
AUTOPAGE exact=16031 google=19433 extra=3402 budget=16836 auto=16167
FLOW page=1 flowTw=16176 budgetTw=16836 overTw=-660 needTw=16120 writtenTw=16167 f=1.0
```

`writtenTw` 16167 against a 16836 budget is 669 twips of slack, so no rewrite, no squeeze and no
shave — and Google lays 19433, 2597 twips over the sheet. The two arms that exist both refuse this
page: the last-body-gap arm requires a non-negative judged slack (here -2733), and every arm is
skipped on a rewritten page (`!ctx.autoPage`), which this page is.

The change was one helper and one call site in `DocxWriter`: `shaveBodyGaps(pg, wantTw)` gives up
the page's TOP-LEVEL `w:before` gaps, largest first, never the first one (shaving the top margin
translates every line down — measured 10 Dec on `very-long-single-column-table`, share5 2.36 ->
70.09), and refuses a partial payment. It is called when `writtenTw + googleExtraTwSeen >
pageBudgetTw`, on both the rewritten and the plain page.

## Before and after, both measured

| | before | after |
|:--|--:|--:|
| Google refusals | 52 | **28** |
| Google page count matches source | 192 | **199** of 227 rendered |
| of the 52 refused, now matching | — | **20** |
| newly refused | — | **0** |
| documents passing every check (clean) | **10** | **0** |

Conversion: 244 in 86 s. Google: 227 of 244 rendered (17 upload failures, recorded, not counted as
passes), scored by `gvbatch.py` against the source PDFs.

## Why it was reverted

The 10 documents that were clean went to 0 clean, and every one of them fails the same check:

```
18_centred_heading_left_body_txtpos            -> 18_displacement
19_hanging_indent_txtpos                       -> 18_displacement
26_footnote_marker_bottom_note_txtpos          -> 18_displacement
32_serif_nondefault_body                       -> 18_displacement
37_font_not_embedded_substitution              -> 18_displacement
45_coloured_callout_box                        -> 18_displacement
47_grey_body_black_headings                    -> 18_displacement
49_coloured_background_block_paragraph         -> 18_displacement
51_two_cm_margins                              -> 18_displacement
54_two_column_body_full_width_header_footer    -> 18_displacement
```

`regress.py --check` passed on the LibreOffice leg — share5 did not rise — so this is a defect the
42-check instrument sees and the pixel score does not: the content is still in the right place on
the page, but it has moved a little, which is what shaving a paragraph gap does by construction.

**A magnitude threshold cannot rescue it.** The overruns the arm paid on those ten documents,
printed by the arm itself, are LARGER than most refusals':

```
18_centred_heading_left_body_txtpos   want=4421   51_two_cm_margins                want=3212
19_hanging_indent_txtpos              want=4648   54_two_column_body_full_width    want=5365
26_footnote_marker_bottom_note        want=3697   45_coloured_callout_box          want=3486
32_serif_nondefault_body              want=3736   47_grey_body_black_headings      want=4196
37_font_not_embedded_substitution     want=3491   49_coloured_background_block     want=3720
```

So "pay only a big overrun" would pay exactly the pages that must not be touched. The fact that
separates them is not the size of the overrun: it is that Google renders those pages fine, and the
writer cannot see that from the page's own geometry — `googleExtraTwSeen` is an over-estimate on
those pages, not an under-count.

## State after the revert

Engine reverted to `807d2127417fe090`, engine rebuilt, corpus rebuilt (244 in 1.4 min), verdict
store restored to the measurement committed earlier this run:

```
244 verified | 10 pass every check offered | 182 fail at least one | 52 refused (page count)
on the engine in the tree (807d2127417fe090): google 244 of 244, libreoffice 244 of 244
regress.py --check: PASS - nothing got worse in both formats, and the table matches this engine.
```

## What the next `[page-count]` run should test

Not the gaps. The gap shave is now measured: it converts refusals into displacement one for one.
The question left from `10DEC-THE-57-REFUSED-...-fixer.md` stands and is now sharper — for the 28
documents that still render one extra sheet, the page is over its budget by 575-1711 pt while its
own sum says it fits, and its body gaps cannot pay that. What must change is the LINE HEIGHT the
writer charges against what Google lays, not where the lines sit: a construct that reduces
`writtenTw` (pitch inside the line, which is already implemented and was measured at a median
-25.18 when applied document-wide) scoped to the page, the way the auto-page rewrite is scoped.
