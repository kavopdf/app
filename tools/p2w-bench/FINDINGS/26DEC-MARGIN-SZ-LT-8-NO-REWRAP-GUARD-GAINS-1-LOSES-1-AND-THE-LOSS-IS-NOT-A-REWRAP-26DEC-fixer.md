# 26 DEC — the `margin` sz<8 border-inset with a no-rewrap guard: Google +1 check, −1. REVERTED, and the loss is NOT a re-wrap.

26 Dec 2026, fixer (00:14 IST slot). Stage B, frozen row `defect-group-big:margin`, **attempt 4 of 10** by the ledger's counter.

NOTE: a concurrent fixer run (the other cron) built the same idea in the same hour and recorded
its own arm at 00:25 as "ATTEMPT 4/10 ... sz 1-7 border-inset with a no-rewrap guard, 79 docs
moved, Google 0 gained / 0 lost, LO +1, reverted". Its guard and its measured set differ from
this one (79 documents moved against 80 here; 0/0 against +1/-1 here). Both are recorded; the
ledger's `attempts` counter was 3 before this record and is 4 after it.

## What attempt 3 landed and what was left

Attempt 3 (25 Dec, `a4720e876`) landed the border-inset subtraction scoped to `w:sz >= 8`:
the cell's own left rule is subtracted from the emitted `w:ind` because a renderer lays the
content inside the border. Google +2 checks / −0. The `w:sz=4` case was left out because the
unguarded form (attempt 2) lost `23_line_pitch` on `table-with-merged-cells`, and the note
written then said the 10-twip shift "re-wrapped one cell".

## The change (one file, `DocxWriter.java`)

1. at `table()`, after the landed `leftBorderTw` line: when `0 < lbSz < 8`, subtract
   `lbSz * 5 / 2` only if a greedy wrap count at the narrower measure is not larger than at the
   wider one.
2. new `textWrapLines(String cell, float cellSz, float availPt)` — the same half-em-per-char
   greedy estimate `clampWrapInset` already uses, asked one question: does narrowing the measure
   add a line?

## Measured — the changed set

Engine built (7 s), corpus converted 244/244 (3.9 min, engine `2f28c16f675650e8`).
`word/document.xml` sha256 vs HEAD's: **80 of 244 changed**, 164 byte-identical.
The unguarded form (attempt 2) changed 82, so the guard blocks exactly 2 documents.

## Measured — Google (primary), all 80 changed documents

`gcheck.py --tag p2w-marginsz4-25dec --suffix msz4a` (80 of 80 scored, 0 refused):

| document | HEAD Google | after | check |
|---|---:|---:|---|
| table-with-rotated-header | 42/47 | **43/47** | gained `47_margins` |
| table-with-merged-cells | 46/47 | **45/47** | LOST `23_line_pitch` |
| the other 78 | same | same | — |

    Google  clean 28 -> 28   refused 0/244 -> 0/244   gained 1 check, lost 1

LibreOffice was not measured: Google (primary) lost a check, and OWNERSHIP 4t says an arm that
does not move Google is reverted whatever LibreOffice did.

## What this proves: the loss is not a re-wrap

Diffed `word/document.xml` for `table-with-merged-cells` between HEAD's build and the arm's:
**77 paragraphs** changed, every one a cell whose `w:ind w:left` fell by 10 twips
(`1188->1178`, `803->793`, `682->672`, `66->56`, ...). The cells are `w:tcW=980` (49 pt) wide,
so the measure GREW by 0.5 pt — a re-wrap cannot be the cause, and the guard's estimate was
right about every one of them.

`23_line_pitch` (verify_google.py:6620) pairs consecutive baselines inside a column bucket
(`round(x/2)*2`). A first reading said the 0.5 pt shift flips a line into the neighbouring bucket
and changes the paired-gap population. **That reading is NOT supported by the check's code** and a
read-only sub-agent (this run) checked it: `pitch_pairs(src, gd)` takes `a = src` — the SOURCE PDF,
which no engine change touches — and the b-side bucket key is used only in the `bestn < 2` gate
(verify_google.py:6641-6646), never for pairing, which goes through the bucket-free `bidx`
text→y index. With one paragraph per cell (91 cells, 91 paragraphs, no cell with differing
`w:left`), a 0.5 pt shift can drop at most ~1 of ~78 pairs, so a median cannot cross 1.0 pt on it.
**The mechanism of this loss is therefore UNESTABLISHED** — what is measured is only that the
document went 46/47 -> 45/47 with `23_line_pitch` newly failing and that every changed paragraph
differs by 10 twips of `w:ind` and nothing else. No check-level proof was attempted and the check
was not touched.

So the sz<8 route is closed for this lever, and the mechanism the next run would need is named
above as unestablished rather than guessed. What would be left for the `w:sz=4` cells is a
proof that the check is measuring the wrong thing on this document (a check-level finding, not
an indent guard) — nothing was attempted on that here.

## State after the revert

Source reverted, engine rebuilt at HEAD `108b18688a15b3fc`, corpus reconverted 244/244, the
Google store restored to HEAD (the 80 arm records were measured on arm bytes and cannot
describe this engine), `regress.py --check` PASS.
`defect-group-big:margin` is **4 of 10 attempts**, still open; the snapshot still reads 13 open.

## Sub-agents deployed this run (two, read-only)

1. **23_line_pitch bucket-flip proof** — refuted the bucket-flip explanation above from the check's
   own code (a-side is the source PDF; b-side buckets only gate `bestn < 2`; one paragraph per cell
   so at most ~1 pair can drop). It also named the narrower general fix that would be legitimate
   (match b lines by proximity to the a-column key instead of an independent bucket) and said it
   must NOT be made on this evidence because it would not have rescued the arm.
2. **Attempt-counter audit** — `ATTEMPTS.json` `defect-group-big:margin` is internally consistent
   (attempts 4, history 4) and UNDER-counts by one: the run numbering reads 1, 2, 3, 4, 4, so a
   fifth attempt (the 25 Dec attempt 2) was described but never written to history. The
   `attempt 5/10` that skip.py printed is a cross-tier total: `attempts_for()` sums the sibling
   keys `defect-group-big:margin` (4) + `defect-group:margin` (1) = 5 (skip.py:232-251, 474-481),
   while the stored per-key counter is 4. No counter malfunction.
