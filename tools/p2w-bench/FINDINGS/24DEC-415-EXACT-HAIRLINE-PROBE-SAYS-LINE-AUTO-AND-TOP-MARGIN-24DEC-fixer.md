# 24 DEC — the 415 exact-hairline probe: Google lays 20.00 pt pitch once w:line is auto, and the
# remaining 11.32 pt is the top margin. 42/42 in Google on one hand-edited .docx.

24 Dec 2026, fixer. Stage B, frozen row `defect-group-big:gate`, **attempt 3 of 10**.

This is the one-document probe the 23 Dec finding
(`23DEC-EXACT-RULE-HAIRLINE-CHARGED-AS-A-FULL-LINE-BOX-413-414-415-fixer.md`) named as the
measurement that decides the `18_displacement` class. It was built and rendered this run, on both
renderers. No engine file was changed; the probe is a hand-edited copy of the tree's
`415_inline_images.docx`.

## What was changed

The tree emits two flow paragraphs on `415_inline_images`:

    p1  <w:spacing w:before="0"   w:line="13" w:lineRule="exact"/>   text top at the margin
    p2  <w:spacing w:before="387" w:line="13" w:lineRule="exact"/>   w:before = 19.35 pt

`w:line="13"` tw is `hairlinePt(11)` = 0.6485 pt; the writer's contract is before + hairline = the
20.00 pt pitch the source drew.

**Probe A** (the finding's own numbers): both paragraphs `w:line="240" w:lineRule="auto"`,
`w:before` 311 / 147 tw.
**Probe B** (A plus the top margin): the same, plus `w:pgMar w:top` 5230 -> 5004 tw (261.5 -> 250.2
pt = the source's first text top 250.18 pt), `w:before` 0 / 147.

## Measured — Google (primary), one Drive export each, `gone.py --no-collect`, `gdisp.py`

| render | line 1 y | line 2 y | gap | med dy | 18_displacement |
|---|---:|---:|---:|---:|---|
| source PDF | 250.18 | 270.17 | 19.99 | — | — |
| HEAD (committed verdict, engine f909929be1cbc03c) | 260.00 | 291.99 | **31.99** | 15.8 (worst 21.8) | FAIL |
| probe A (auto box, before 311/147) | 277.41 | 297.41 | **20.00** | 27.23 | FAIL (worse) |
| probe B (auto box + top 5004 tw) | 250.56 | 270.56 | **20.00** | **0.39** | **PASS** |

Probe B scored through `verify_google.compare()` with its own .docx: **42 of 42, failed []** — the
document is CLEAN in Google (HEAD: 41/42, failing 18_displacement only).

## Measured — LibreOffice (secondary), `soffice --convert-to pdf` + `gdisp.py`

| render | med dy | max dy |
|---|---:|---:|
| HEAD | 3.02 | 3.03 |
| probe A | 28.43 | 28.43 |
| probe B | **1.52** | 1.53 |

LO improves on probe B too (3.02 -> 1.52). LO honours `w:lineRule="exact"`, which is why probe A's
raised `w:before` is what moved LO, not the box.

## What this proves

1. **The falsifier did not fire.** The finding said: if Google's render gap stays 31.99 pt the box
   is not driven by `w:line` on this construct. The gap is 20.00 pt with `w:line="240"
   w:lineRule="auto"`. Google lays the declared pitch; it is the `exact` hairline it charges as a
   full line box (1.149 em at 11 pt = 12.64 pt).
2. **The box alone does not clear the document.** With the pitch right, both lines sit 11.32 pt
   low because `w:pgMar w:top` = 261.5 pt against the source's first text top 250.18 pt. Probe B
   removes that and the document goes 42/42 in Google and 3.02 -> 1.52 pt in LO.
3. **The top-margin offset is general** (sub-agent read, `24DEC-AGENT-TOPMARGIN-415.md`):
   `w:pgMar w:top` is written as `0` (`DocxWriter.java:4994`) and then `foldTopGapIntoMargin`
   (`:3821`, called `:3550`, single-page only) adds the first paragraph's own `w:before`, which the
   first-line branch set to `b.y - LINE_BASE * linePt` (`:7215`, LINE_BASE 0.8) — the PDF
   **baseline**, not the ink top. For 415: 262.00 - 0.8*0.6485 = 261.48 pt -> 5230 tw. Of the 244
   documents, 202 have w:top>0, **44 of those have a hairline exact first paragraph and 44 of 44
   fail 18_displacement**; measured first-line dy on the 26 with out_runs: 9.49-15.03 pt, median
   11.10, dy/size median 0.949.

## What is left, and the next measurement

The class fix is an engine change in two parts, and it cannot be judged on one document because it
moves every flow line:

1. the flow-line emitter: `w:line="240" w:lineRule="auto"` with `w:before = pitch - box(size)`
   (box = 1.149 em in Google) instead of the `exact` hairline;
2. the first-line top: subtract the ink ascent at the first-line sites (`DocxWriter.java:6195`,
   `:6246`, `:6803`, `:7215`, `:7292`; `ASCENT=0.92` at `:236`) so w:top is the ink top, not the
   baseline.

Then the full corpus: `corpus-convert.py --ensure`, `regress.py --check`,
`gverify.py --plan 0 --restamp-changed`. **Not landed this run** — the probe is one document and a
hand-edited .docx; the engine is untouched and the store is unchanged (no verdict was written:
`--no-collect`).

## Artifacts

    release  p2w-arm415-exactbox-24dec   415_inline_images.docx  (probe A)
    release  p2w-arm415b-autobox-24dec   415_inline_images.docx  (probe B)
    render   /scratch/work/exp/415_inline_images__exactbox24dec.pdf
    render   /scratch/work/exp/415_inline_images__autobox24decb.pdf
    renders  /scratch/work/arm415/head/, /scratch/work/arm415/arm2/  (LibreOffice)

## 24 Dec, later — the same two edits on 413 and 414: both 42/42 in Google

The finding above says the three documents share an identical displacement signature (HEAD 41/42,
failing `18_displacement` only; med_dy 15.8, worst 21.82). Probe B was repeated on the other two,
each with its own emitted numbers (`before2` 787 -> 547 tw on 413, 387 -> 147 on 414; top margin
minus 196 tw = 9.82 pt on both: 2030 -> 1834, 5630 -> 5434), `gone.py --no-collect`, release
`p2w-arm413414-autobox-24dec`:

| document | HEAD Google | probe B Google | 18_displacement med_dy | gdisp mean abs dy |
|---|---:|---:|---:|---:|
| 413_tagged_pdf_actualtext | 41/42 | **42/42** | 0.0 | 1.88 |
| 414_transparency_softmask | 41/42 | **42/42** | 0.0 | 1.89 |

Three of three, each scored with its own hand-edited .docx through `verify_google.compare`.
Still not landed: hand-edited .docx on one family; the engine change and the full-corpus
measurement remain the next run's work.
