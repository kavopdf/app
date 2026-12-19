# `350_question_paper`: the fractional auto line is LOAD-BEARING for Google's page count

19 Dec 2026, relay run (took the slot from a dead :50 run at 14:18 IST). Row
`regression:350_question_paper` (STAGE B row 1). Two attempts this run, both measured on both gates,
both refuted, nothing landed. **The lead in `QUESTION-PAPER-PAGE-PITCH-IS-A-FRACTIONAL-AUTO-LINE-19DEC-relay.md`
is now closed: it named the right mechanism and the wrong repair.**

## What was already known

The shipped bytes render the page 80.7 pt short of the source. 35 of 70 paragraphs carry a pitch under
one line box and are emitted as `w:line="17"` / `w:line="168"` with `w:lineRule="auto"` - 240ths of a
line, which both renderers floor to their own minimum.

## Attempt 3 - re-emit the sub-box pitch as `lineRule="exact"`

The reasoning: a pitch under one box is a baseline offset, not a line, so `exact` (honoured to the twip
by LibreOffice and Word) is the faithful construct.

Measured, LibreOffice, shipped bytes:

| | pages | `[08]` pitch | last y |
|---|---:|---:|---:|
| source | 1 | 26.6 | 837.3 |
| HEAD (`auto`) | 1 | 24.7 | 756.6 |
| arm (`exact`) | **2** | **40.6** | **840.0** |

Worse on every count, and structurally: the engine's own flow model, given the taller exact line,
merged the label fragment into the question paragraph (`1a. [08]schemas.` as one `<w:p>`,
`w:line="177" exact`). Reverted the same run; the tree is back to `76ea28c21e01ef34` and all 244 rows
read current again.

## Attempt 4 - the ablation, on BOTH gates

`-Dp2w.keepauto=0`, i.e. no per-page auto construct, shipped bytes (ConvertOne + `postpass.py`),
published through `probe-docx.sh` and rendered by Google Drive for real:

| | pages | `[08]` pitch | last y | Google |
|---|---:|---:|---:|---|
| source | 1 | 26.6 | 837.3 | - |
| HEAD (`auto`) | 1 | 24.7 | 756.6 | **39/42, 1 page** |
| ablation (no auto) | 1 | **26.6** | 830.3 | **34/42, 2 pages** |

So the ablation does exactly what the lead predicted on the secondary gate - the pitch is restored to
the source's 26.6 pt to the tenth and the page height to within 7 pt - and on the primary gate it
turns the document into a **page-count refusal**. The compaction is the price of the correct page
count, and a refusal is worse than a compact page under OWNERSHIP.md §4d.

## Why, and what is left

`e46dc8b21` (10 Dec 2026) is the commit that first let the auto construct reach this page (provenance
in `350-question-paper-auto-construct-provenance.md`), and the repo's own 14 Dec bisect
(`7f55d2df4`) says the same: default 58.96, `-Dp2w.keepauto=0` 0.38. The 14 Dec repair - keep `auto`
only where the modelled excess is under half the sheet - was reverted (`474c56497`) because it
re-refused four documents in Google. Attempt 4 shows why that trade is unavoidable at this level: on
this document the construct is what Google needs to stay on one sheet.

The remaining repair is therefore **not in the writer and not in the predicate**. The page draws
`1a.` 1.0 pt below the question line and `[08]` 0.4 pt below that - three fragments on one visual
line, which the segmenter splits into three paragraphs. Give each its own line box and no renderer
can lay it (every one of them has a minimum); merge them into the one paragraph they are and there is
no line box to spend, so the pitch stops mattering and the page count cannot move. That is a
`PdfToWord` change, and it must be measured on the full corpus plus a Google render of every document
that carries same-baseline fragments - the 67 the earlier finding counted is the population, and
`18disp_rank1.py` / `19DEC-rowdiffuse.py` are the instruments already in the tree for it.

## Evidence

* `tools/p2w-bench/ATTEMPTS.json` - attempts 3 and 4 on `regression:350_question_paper`.
* `/scratch/work/arm/probe.json` - the 34/42 record, 8 failing checks named.
* LibreOffice renders: `/scratch/work/lo/350_question_paper.pdf` (HEAD), `/scratch/work/lo/v2.pdf`
  (attempt 3), `/scratch/work/arm/350_question_paper.pdf` (attempt 4).

## Correction, same run - the fold is not the height fix

The last section of this file calls merging the same-baseline fragments "the remaining repair". A
second Explore agent mapped the segmentation (`350-question-paper-segmentation-map-19DEC-relay.md`)
and it corrects the direction: the 2.0 pt same-baseline tolerance **already passes** on these
fragments - they are split by the 0.62 spanning-slice ordering rule, `sameRow`'s left-hand rejection
and `prev.hardEnd`, not by y - and a fold **removes line boxes**, which Google bills (~2.75 pt each),
so it can only make the page SHORTER. It cannot restore the 80.7 pt and it moves the height opposite
to removing the auto construct. So the fold is a page-count-safety arm, not the height arm; the
height arm has not been found yet, and the 80.7 pt stands as an open measurement.
