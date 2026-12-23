# 401_TRIFOLD_BROCHURE — THE PITCH IS 13.0 pt AND GOOGLE CHARGES 19.11 pt, AND `auto`'s `w:before` IS EXACTLY RIGHT FOR GOOGLE AND WRONG FOR LIBREOFFICE

23 Dec 2026, fixer slot. Row `open:401_trifold_brochure`, frozen and open, attempt 3 of 3 not spent
this run (see "what this run did not do").

## The measurement, from the instruments that already exist

`benchmarks/gverify/401_trifold_brochure.json`, engine `64b0ff96fafdab9b`, 23 Dec 01:0x:

    failed   04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch,
             45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge
    18       page 1: runs 19, n_out 19, budget 2, every_run_out true, worst 99.38 pt

The page is not displaced as a block and it is not a sawtooth. It is a **constant offset plus a fixed
over-advance per line**, and the two halves have different causes:

| run (source y) | dy | step |
|---|---|---|
| `WAREHOUSE SOLUTIONS` (110.40) | +47.40 | — |
| `Grade A space,` (143.16) | +57.89 | |
| `ready to occupy.` (157.16) | +68.23 | |
| `SPECIFICATIONS` (163.92) | +63.35 | |
| `Clear height` (182.30) | +74.92 | |
| `Floor load` (195.30) | +81.03 | **+6.11** |
| `Docks` (208.30) | +87.15 | **+6.12** |
| `Power` (221.30) | +93.26 | **+6.11** |
| `Sprinklers` (234.30) | +99.38 | **+6.12** |

The four specification rows are a fixed 13.00 pt pitch in the source (182.30, 195.30, 208.30, 221.30,
234.30 — PyMuPDF, page 1, this run). Every one of them advances **19.11 pt in Google**: 13.00 + 6.11.

## Why 19.11, and it is arithmetic rather than a theory

Read out of the built `.docx` (`/scratch/work/p2w/out/401_trifold_brochure.docx`, this run): the
`Clear height` paragraph carries

    <w:spacing w:before="200" w:after="0" w:line="10" w:lineRule="exact"/>     <w:sz w:val="15"/>

so the engine writes the row as `before` 10.0 pt + a hairline `line` 0.5 pt, and the type is 7.5 pt.
`DocxWriter.spacing()` writes that under `w:lineRule="exact"`. Google Docs does not implement
`exact`: it lays its own box and charges BOTH spacing attributes on top of it —

    Google advance = w:before + w:line/20 + r * size

    10.0 + 0.5 + r * 7.5 = 19.11 pt   ->   r = 1.148 em at 7.5 pt

against the 13.00 pt the page drew. So the over-advance is the hairline **plus** the reader's box
standing on the pitch the engine already paid, and r falls out of the measurement at 1.148 em —
consistent with the per-face boxes measured on 17 Dec (NotoSans 1.3620 at 20 pt; the ratio is not
constant across sizes).

A second number falls out and is worth recording separately: the engine's own pitch here is
**10.5 pt**, not the source's 13.0 pt — it writes the four specification rows 2.5 pt tighter than the
page drew them. So two errors of opposite sign are on top of each other, and a fix that only removes
Google's `r * size` charge would leave the document 2.5 pt per row TIGHT. Any next arm must fix the
engine's own pitch as well, and that is a second, separate measurement.

## The number that makes this a renderer split, not an engine bug

The `auto` construct already in the file writes
`before' = before + line/20 - 1.15 * size` and `w:line="240" w:lineRule="auto"`. For this page:

    before' = before + line/20 - 1.15 * size = 10.0 + 0.5 - 8.625 = 1.875 pt
    Google lays  before' + w:line/20 + r*size = 1.875 + 0.5 + 8.61 = 10.99 pt

which is the ENGINE's own 10.5 pt pitch, not the page's 13.0 pt: the auto construct is exact for
whatever pitch the engine solved, and the engine solved the wrong one. Both halves have to move.

So the construct that is already in the tree computes, for this document, the exact `w:before` that
makes Google lay the page correctly. It was measured and refused because **LibreOffice honours
`lineRule="exact"` and is already correct to 1.6 pt**: arm A on this document moved LO from 1.6 pt to
13.4 pt (`BLOCKERS.md`, 22 Dec). The primary renderer wants the construct the secondary renderer
cannot use.

That is the whole of this class in one line: **Google charges `before` + `line` + its own box on the
same line, so every flow line is over-advanced by the reader's box; `auto` cancels that exactly for
the pitch the engine solved, LibreOffice is already correct under `exact`, and an anchored text box
is a construct Google drops (`google_safe`, arm 1 on `txt:eq-inline-01`).**

## What this run did not do, said plainly

It did not spend attempt 3. An attempt is a change, built and measured; this run measured the
document and the construct arithmetic and built nothing, and an unbuilt arm recorded as an attempt is
the false record `OWNERSHIP.md` forbids. The row stands at 2 of 3 attempts.

## What the next attempt on this class should be, and it is not another `w:spacing` form

The remaining construct that BOTH renderers implement for a fixed pitch is a **table row with an
exact height** (`w:trHeight w:hRule="exact"`): Google honours table row heights and LibreOffice
honours them, and neither of them re-derives a line box inside one. For a block of lines whose pitch
is below the reader's line box, write the block as one row per line at the drawn pitch instead of as
flow paragraphs. That is a change to *what the lines are written as*, it is measurable on this
document alone first, and it is not one of the four `w:spacing` levers this class has already spent.
Do not re-run `pitchinline`, `autoEm`, `lineRule=auto` or `lineBox=natural` on this row: all four are
measured and refuted in `BLOCKERS.md` and in `DO-NOT-REBUILD-REGISTER-16DEC-agent.md`.
