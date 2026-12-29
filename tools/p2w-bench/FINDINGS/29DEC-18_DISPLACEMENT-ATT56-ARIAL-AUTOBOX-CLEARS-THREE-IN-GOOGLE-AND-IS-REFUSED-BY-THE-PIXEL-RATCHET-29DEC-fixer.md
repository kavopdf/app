# 18_displacement attempt 56 — the ARIAL AUTO-BOX arm clears three documents in Google and is REFUSED by the pixel ratchet

**29 Dec 2026 · fixer slot 11:00 IST · Stage C** (snapshot CLEAR; Google refused 0 of 244, LibreOffice
refused 0 of 244; Google clean 33 of 244, LibreOffice 77 of 244 at the start)
· engine in the tree `315bbe2480f682a8` → arm `6fbb89eafac328a1` → **REVERTED**

## What was built

The next arm named by attempt 55 and by the 29 Dec blast-radius agent
(`FINDINGS/29DEC-18_dB-07-AGENT-18DIS-ARIAL-AUTOBOX-BLAST-RADIUS-14-DOCS-ZERO-CLEAN-29DEC-agent.md`).

Attempt 55's box-exact arm is scoped to a document that carries no anchored shape (16 of 244), and it
never reaches the four anchor-free documents that still fail `18_displacement` alone (413, 414, 417,
362) because their tallest run is **Arial**, not DejaVuSerif — they stay in the hairline-exact branch.

The arm, in `DocxWriter.spacing()`: for a flow paragraph whose tallest run is Arial-family
(`Arial`, `Helvetica`, `Liberation Sans`, `Arial Narrow`) at >= 9.5 pt, in the exact branch, write the
auto line box that `spacing()` already writes for the auto branch:

    w:line="240"  w:lineRule="auto"
    w:before = before + line - round(1.15 * size * 20)      (floor: w:line = before+line, w:before = 0)

Scope: the same anchor-free document predicate as attempt 55 (`boxExactDocOk`, set from the first
pass's own bytes), gated by `p2w.arialAuto` (default on). No page-first correction — that is the
construct the 29 Dec agent computed.

## Measured

Engine `6fbb89eafac328a1`, 244/244 reconverted, **7 of 244 `word/document.xml` moved** (`docx-moved.py`):
410_form_xobject_reused, 412_page_labels_roman, 413_tagged_pdf_actualtext, 414_transparency_softmask,
416_many_tiny_pages, 417_rotate180_and_mirrored, 602_bookmarked_annual_report — exactly the 7
anchor-free documents the blast-radius agent named. 362_price_list_dense carries no qualifying
paragraph (0 Arial flow paragraphs at >= 9.5 pt).

Google, `gcheck.py` on release `p2w-arialbox-eng-29dec`, suffix `arialbox29decA`, all 7 measured:

| document | Google before | Google after | LibreOffice |
|---|---|---|---|
| 410_form_xobject_reused | 40/42 (18, 23) | **42/42 CLEAN** | 42/42 |
| 413_tagged_pdf_actualtext | 41/42 (18) | **42/42 CLEAN** | 42/42 |
| 414_transparency_softmask | 41/42 (18) | **42/42 CLEAN** | 42/42 |
| 412_page_labels_roman | 39/42 (18, 23, 44) | 41/42 (18) | 42/42 |
| 416_many_tiny_pages | 39/42 (18, 23, 44) | 41/42 (18) | 42/42 |
| 417_rotate180_and_mirrored | 41/42 (18) | 41/42 (18) | 42/42 |
| 602_bookmarked_annual_report | 39/42 (18, 23, 52) | 39/42 (18, 23, 52) | 41/42 (52) |

**Google clean 33 -> 36 of 244.** LibreOffice: 244/244 re-measured on the new engine, 77 clean
unchanged, no LO verdict lost, refused 0/0.

## Why it is REVERTED: the pixel ratchet

`regress.py --check` REFUSED — the LibreOffice pixel table (`benchmarks/RANKING.csv`, measured on this
engine, 243/243) rose on six documents:

| document | share@5 before | share@5 after |
|---|---:|---:|
| 417_rotate180_and_mirrored | 5.50 | 10.69 |
| 412_page_labels_roman | 0.00 | 1.74 |
| 602_bookmarked_annual_report | 0.00 | 1.72 |
| 413_tagged_pdf_actualtext | 0.38 | 0.78 |
| 414_transparency_softmask | 0.00 | 0.06 |
| 321_auditors_report | 0.41 | 0.90 |

`321_auditors_report`'s `word/document.xml` did not move, so its +0.49 is the measurement noise floor
of this metric; the other five are the arm.

## The mechanism of the cost, and why no construct predicate saves it

Under `lineRule="exact"` the reader puts a paragraph's first baseline at `LINE_BASE * line`
(0.8 x the 0.65 pt hairline = 0.52 pt below the box top) and advances `before + line`.
Under the 1.15 em auto box the baseline sits one ASCENT (0.905 em) below the box top and the advance
is 1.15 em. Keeping the advance (before' = before + line - 1.15*size) therefore lifts the first
baseline of every rewritten paragraph by `(1.15 - 0.905)*size - (1 - 0.8)*line`
= 0.245*size - 0.13 pt — 2.57 pt at 11 pt, 3.79 pt at 16 pt — while every following line stays on
the pitch. That sawtooth is the share@5 rise, and the ascent-box form (which fixes the baseline)
leaves Google's advance loose by 0.245 em a line, which is the 18_displacement this arm exists to
clear. Both cannot hold from one 1.15 em box: advance - baseline-offset = 0.245 em, and the hairline
the exact branch draws is 0.65 pt.

## What was done with the tree

Engine reverted to `315bbe2480f682a8`, corpus reconverted (244/244 same as the manifest,
`docx-moved.py`: 0 moved), `regress.py --check` **PASS**. `ATTEMPTS.json` carries the attempt
(18_displacement, 55 attempts, reverted, moved 3); `skip.py --reset 18_displacement` lifted the
automatic skip the tally triggered so the classpick ceiling stays 244 of 244 (the ceiling read 41 of
244 with the class skipped: 203 documents held back).

## Next

The 3 documents this arm clears are real and the construct is right for Google. What blocks it is the
first-baseline sawtooth. A construct that puts the baseline back AND keeps the advance would have to
spend the 0.245 em on the NEXT paragraph's `w:before` (a flow-level compensation, not a per-paragraph
spacing) — the engine's flow model already solves `beforeTw` per paragraph, so that is a change in
`flowRow`/`flowFromBox`, not in `spacing()`.
