# Pitch-in-line is a real page-count lever and a real pixel trade — at every scope

**09 Dec 2026 · fixer run · attempt 1 on `defect-group:page-count`, the 190 refused documents**

## What was in hand

No patch. The row was taken because `gverify.py --report` reads **190 refused** of 244 on the
engine in the tree, and HARD RULE 0 makes that the only work until it reads zero.

Three stale leads were checked and NOT re-run blind:

* `fa45d2bad` (the rung refused over ten rows) — already superseded at HEAD by `rungRepairs()`,
  and the rung is not the page-count lever for the text-flow documents. Not touched.
* `6fc88ecea` (the scoped per-page auto line box) — **in HEAD's history but not in its source**:
  `googleExtraTw` and `GOOGLE_LINE_EM` do not exist in `DocxWriter.java` at HEAD. Superseded by
  `1b676f5e0`. Its diagnosis survives; its code does not.
* `p2w.pitchinline=1` — the switch was already in the source, never measured on the real
  renderer for the class.

## What the class actually is

Verified from `benchmarks/gverify/*.json`, not from a report:

    190 of 244 refused | 190 render MORE pages than the source | 0 render fewer
    delta (pages - want):  +1: 168   +2: 16   +3: 1   +4: 1   +5: 2   +8: 2
    already pixel-clean among the refused (share5 <= 1.0 AND text_recall >= 99.9): 110
    surplus page: median 16 words, one drawing; 117 of the 168 one-page overflows carry <= 20 words

So the class is not one document construct — it is a **short tail spilling onto one extra sheet**,
spread evenly across families (largest family 31 of 190). 110 of them are already clean on every
page that was compared; the page count is their entire defect.

## The lever, measured on the real renderer

`pitchinline` moves the whole pitch from `w:before` into `w:line` and sets `before="0"`. Google
does not implement `lineRule="exact"`: it lays its own line height and charges `w:before` on top.
Removing the `before` removes that charge.

Measured through a real Drive round-trip (`probe-docx.sh`: docx -> Google Doc -> PDF export ->
score), document-wide:

| document | before | after |
|:--|:--|:--|
| `19_hanging_indent_txtpos` | 2 pages, refused | **1 page, 41/42** |
| `16_right_aligned_amounts_txtpos` | 2 pages, refused | **1 page, 41/42** |
| `mobile-bill` | 2 pages, refused | **1 page, 45/47** |
| `01_stamp_rotated_15deg_upright` | 2 pages, refused | 2 pages, refused (not a line-pitch document) |

The lever is real: 3 of 3 text-flow documents recovered, matching the 08 Dec finding's
`19_hanging_indent_txtpos` result exactly.

## The scoped build — what this run made

The 191 finding says every document-wide lever fails because *every page pays for the pages in
danger*. So the construct was scoped per page:

* `GOOGLE_LINE_EM = 1.18f` — the line box Google lays, used as a **prediction only**, never
  written into the XML.
* `gxAccum()` — `r*size - lineTw` per flow line, accumulated into `ctx.googleExcessTw` per page.
* In the page loop: a page whose written height **plus that excess** passes the paper gets one
  extra candidate — the whole pitch in `w:line`, `before="0"` — accepted when it is no taller on
  the engine's own measure. The squeeze path stays keyed to the engine's own height, so the
  LibreOffice leg should not have moved.

It was gated wrong twice and both were caught by measurement, not by reading:

1. First build: the test was `writtenTw > pageBudgetTw`. **Never fired** — the engine thinks these
   pages fit; only Google overruns. `debugFlow` showed `overTw=-720`.
2. Second: the accumulator skipped the measuring pass, so the excess was always 0. Same result.
3. Third: acceptance was `wPi < bestWritten`. **Never true** — the transform preserves
   `before + line` to the twip by design (`measuredTw 16116, pitchInlineTw 16116`). Changed to
   `<=`.

## What it measured

**Google — the lever survives scoping.** All three text-flow documents recovered, same verdicts
as the document-wide build:

    19_hanging_indent_txtpos            1 page   41/42
    16_right_aligned_amounts_txtpos     1 page   41/42
    mobile-bill                         1 page   45/47

**LibreOffice — it does not.** Complete 244-document conversion, 243 scored:

    proxy clean, candidate never taken (== HEAD):  147
    proxy clean, candidate taken:                   46
    census: content-loss 11, displacement 135, mixed 51, clean 46

**101 documents lost on the pixel leg.** Narrowing further did not help: excluding the page's
first line — the only line whose baseline the engine models explicitly — still measured 46.

## Why, in one line

`w:line` with `lineRule="exact"` and a **tall** box places the glyph at the **bottom** of the box,
not the top. Moving the gap out of `w:before` and into `w:line` therefore moves every converted
line **down by exactly that gap**. The declared sum `before + line` is preserved; the **baseline**
is not. This is a per-line cost, not a per-page cost, which is why scoping cannot pay it down.

## Verdict

**Reverted. Nothing committed.** `pitch-in-line` is closed as an attack on this class at every
scope tried: document-wide (08 Dec, median -25.18), per-page, and per-page-excluding-first-line.
It is a genuine page-count lever and a genuine pixel trade, never a free fix.

What is left for the next run: the 110 already-pixel-clean refusals need a construct that changes
**what Google lays** while leaving the **LibreOffice baseline untouched**. `w:line` cannot be that
construct, because LibreOffice and Google disagree about where text sits inside a tall exact box.
The remaining candidate is the **trailing block's `w:before`** — the footer gap the 08 Dec finding
measured at 5826 twips against a needed 1572 — which moves the block, not the line, and so cannot
compound down the page.
