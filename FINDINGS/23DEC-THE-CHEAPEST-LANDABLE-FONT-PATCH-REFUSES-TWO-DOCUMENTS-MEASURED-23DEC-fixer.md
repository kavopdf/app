# 041122 and its fillable twin: the "cheapest landable patch" turns two documents REFUSED — measured, not landed

23 Dec 2026, fixer. Stage B, frozen row `defect-group-big:font`, attempt 1 of 10.

`FINDINGS/stagA-01-THE-12-UNDECIDED-ROWS-AND-WHERE-THE-LEVERAGE-ACTUALLY-IS-23DEC-agent.md`
ranked this arm **LANDABLE** and called it *"the single cheapest unapplied engine patch of the
twelve (1 file, 40 added lines)"*. It applies cleanly to HEAD (`git apply --check` exit 0, 0/40 lines
already present). Applied, built and measured this run, it is not landable.

## What the patch does

`FINDINGS/22DEC-041122-THE-TEXT-IS-WRITTEN-AT-1PT-BECAUSE-Tf-IS-NOT-THE-SIZE-22DEC-relay.patch` -
`PdfToWord.java`, three hunks. `041122-Account_Opening_Form` and
`Account_Opening_Form_Fillable_filled` set `/F1 1 Tf` and scale the text matrix by 10, so
`Glyph.size` reads 1.000 where `Glyph.sizePt` reads 6.000 on all 47,477 glyphs of each, and every
`w:sz` in the HEAD build of both documents is `"2"` - one point.

## Measured

Built at `6be4f94ad44d616c` (HEAD + the patch), corpus reconverted (244 documents, 4.2 min, 6
workers), both affected documents uploaded to Google and exported.

    REFUSED: 041122-Account_Opening_Form                 rendered to 12 page(s), the source has 9
    REFUSED: Account_Opening_Form_Fillable_filled        rendered to 12 page(s), the source has 9

Before the arm, on HEAD `ded5e02b6021dfbd`, `gverify.py --report` reads **0 refused of 244** for
Google and **0 refused of 244** for LibreOffice - neither document is refused today.

So the arm does not move two documents from failing to passing. It moves them from *measurable* to
**refused**, which is the one state in this pipeline that is worse than a low score: a refused
document is never compared line by line, and the page the user opens is the wrong number of pages.

The patch's own comment predicted this shape and under-called the size - *"LibreOffice 11 pages
against the page's 9, and 01_page_count refused"*. Measured in Google this run: **12 pages against
9**, on both documents.

## Decision

Reverted. The engine is rebuilt at HEAD `ded5e02b6021dfbd`, the corpus is reconverted at
`ded5e02b6021dfbd` (244 of 244 `.docx`), and nothing of the arm is committed.

## What this tells the next run

The `Glyph.size` / `Glyph.sizePt` split is real and the diagnosis in that patch is not wrong - the
text of those two documents IS written at 1 pt in the HEAD build. What is wrong is the dose: taking
`sizePt` at the emission point AND at the glyph field (hunk 1, `if (g.size > 0f && g.sizePt >= 2f *
g.size) g.size = g.sizePt;`) makes the line boxes and the runs agree at 6 pt, and the page then
holds 12 pages of it where the source holds 9. The next attempt on this row should measure the
*emission* half alone with hunk 1 removed, on the same two documents - that is a different arm, and
this finding does not claim its result.
