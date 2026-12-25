# 25 DEC (third run) — `defect-group-big:gate` attempt 10 of 10: the pitch-scoped autoflow arm is inert and does not remove the eq-matrix-05 split

Fixer slot 08:54 IST (25 Dec). Stage B. Frozen row `defect-group-big:gate`, **attempt 10 of 10**.
Outcome: **reverted, row reached its limit (10/10) and is now SKIPPED**. Gate open rows 18 -> 17.

## The lead this attempt took

Attempt 9 (`25DEC-GATE-ATTEMPT-9-…`) left one lead: "a pitch-scoped arm (rewrite only paragraphs
whose pitch is hairline, <=13 tw) avoids the eq-matrix-05 refusal and keeps all 8 cleans."

## The change (property-gated, reverted)

`DocxWriter.spacing()`:

* `exactSpacing(beforeTw, lineTw)` - the `!auto` branch extracted to a method.
* `-Dp2w.autoTight=skip` - the attempt-8/9 guard at the floor (`b < 0` -> `exactSpacing`).
* `-Dp2w.autoPitchMax=N` - apply the auto construct only when the paragraph's pitch
  (`before + line`) is <= N twips.
* `-Dp2w.autoLineMax=N` - the second reading: only when `w:line` (the hairline) is <= N twips.
* `autoFlowScoped(beforeTw, lineTw)` at the two flow call sites (`6434`, `7422`).

**A scope defect found and fixed before measuring.** The first build applied the scope inside
`spacing()` to the combined flag `autoFlowLines() || ctx.autoPage`. HEAD already writes **4,709
`lineRule="auto"` paragraphs over 185 documents** through `ctx.autoPage` (a rewritten PAGE, not this
construct), so the gate turned HEAD's own pages into exact spacing: **189 of 244 word/document.xml
moved for that reason alone**. The scope now narrows only the autoflow term.

## Measured (ConvertAll, 4 documents, props `-Dp2w.lineRule=autoflow -Dp2w.autoTight=skip -Dp2w.autoPitchMax=13`)

| document | HEAD | pitch-scoped arm |
|---|---|---|
| `415_inline_images` | 2,785 chars, 0 auto | **identical**, 0 auto |
| `eq-matrix-05` | 109,569 chars | **120,739 chars, 2 x `w:ind w:right="6004"`** — the split is still there |
| `20_numbered_list_separate_column_txtpos` | 26,844 | 27,924 |
| `76_devanagari_table` | 23,024 | 23,025 |

**The auto construct fires on ZERO paragraphs.** A paragraph whose pitch is a hairline has
`b = pitch - boxTw < 0` by construction, so the tight guard writes `exactSpacing` anyway: a
pitch <= 13 tw scope can never emit one auto paragraph. Full 244-document conversion of the
pitch-scope build: **0 `lineRule="auto"` paragraphs in 244 of 244** (before the scope fix).

The second reading, `-Dp2w.autoLineMax=13` (scope on `w:line`), is byte-identical to attempt 9's arm
on all four documents (415: 2 auto; eq-matrix-05: 4 auto and the same 6004 split; 20_numbered:
30 auto) - already measured and refused at 9/10.

## What was not taken

The Google leg for this arm. The disqualifying split (`w:ind w:right="6004"`, 156 -> 204 paragraphs
on eq-matrix-05) is still present in the bytes and was measured at attempt 9 as a 1 -> 2 page
Google refusal; nothing in this arm removes it.

## State at the end

Engine reverted to HEAD (`f909929be1cbc03c`), rebuilt, `regress.py --check` PASS. Row
`defect-group-big:gate` 10 of 10 -> **SKIPPED**; snapshot open 18 -> 17.
