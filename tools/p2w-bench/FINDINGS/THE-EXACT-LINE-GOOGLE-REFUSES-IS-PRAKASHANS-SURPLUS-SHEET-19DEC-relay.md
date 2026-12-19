# THE SURPLUS SHEET IS AN `exact` LINE GOOGLE REFUSES TO LAY — Prakashan 11 -> 10 in Google, 10 in LibreOffice

19 Dec 2026, relay run (the `:10` cron) that claimed at 13:12 IST. Row `00_page_count`, STAGE A.
Engine in the tree `76ea28c21e01ef34`. This closes the last Google page-count refusal in the corpus:
**Google refused 1 of 244 before this patch and 0 after it.**

## What the previous run left, and what was wrong with its plan

`19DEC-CELL-WRAP-CHARGE-SPEC-FOR-THE-PAGE-FIT` proposed charging a table row as
`max(laid(w:trHeight), tallest cell content)` with a per-face line box, and predicted section 06 at
17 083 tw against a 15 850 tw budget. Built as specified, it moved segment 7 from 15 238 to **15 326
tw - 88 tw, not 1 845**. The spec's row-level table was computed on the `benchmarks/gv-auto/` copy,
not on the corpus build; its own §6 said so. The mechanism was right and the dose was not.

## The measurement that found the real mechanism

One Drive render of the *unfixed* corpus build (11 pages), read with PyMuPDF by baseline:

    page 8  y=306.4  ODIA | PUNJABI | URDU        <- the card row starts
    page 8  y=328.3  ادا  ... 454.2 · Nastaliq · RTL   <- the URDU cell, 9 lines
    page 8  y=469.3  ARABIC | GREEK | RUSSIAN
    page 9  y=13.6   142 / Arabic · RTL / Noto Nastaliq Urdu / Urdu, Arabic   <- the spill
    page 9  y=87.8   27 November 2026 · 11:42 IST  (footer)

The Urdu cell's nine paragraphs are laid at a **15.9-17.8 pt pitch**. At `w:sz 13` (6.5 pt) that is
16.25 pt = **2.5 em** - and the XML says `w:line="55" w:lineRule="exact"`, i.e. the writer declared
2.75 pt and the model charged 55 tw per line. Google lays the face's own box and nothing smaller.

**That is the whole defect.** The source page drew those Urdu and Arabic fragments at a 2.75 pt
pitch, the writer faithfully emitted it as an `exact` line, and Google refuses an exact line below
the glyph box. Section 06's two cards are 70 pt each taller in Google than the model charged; the
segment's true height is ~17 560 tw against a 15 850 tw budget and the tail spills.

## The patch (`tools/p2w-bench/page-fit.py`)

1. **`exact`/`atLeast` line clamped up to the face's natural box.** `para_tw` returns
   `before + max(line, natural_tw(p))` instead of trusting a declaration below the box.
2. **A per-face em table, keyed on the name the writer actually emits.** The writer hyphenates
   (`Noto-Nastaliq-Urdu`), so the lookup normalises; without that the cell matched nothing and was
   charged Latin's 1.18 em.
3. **A row is charged `max(laid(w:trHeight), tallest cell content)`**, with the cell's own `tcW` and
   the engine's own wrap proxy (`0.5 em/char`, `DocxWriter.java:8881`).
4. `shave_table`'s slack stays on the **declaration-vs-content basis it has always used** (a
   separate `legacy_para_tw`), so the shave bound does not move when the charge does.
5. `shrink_cell` will not shave a line box that is already below the natural box - Google lays the
   natural box regardless, so that twip buys no height.

## The face boxes, measured in Google, not assumed

`probe-face-em.py`'s method through the documented route (hand-built .docx -> `gh api` publish ->
`GOOGLEDRIVE_UPLOAD_FROM_URL` -> export PDF -> PyMuPDF baseline pitch), two paragraphs per face at
`w:sz 40`, `before=0`, `line=240 auto`:

| face | pitch at 20 pt | em | cross-check |
|---|--:|--:|---|
| Noto Nastaliq Urdu | 50.00 pt | **2.500** | font hhea 1904/-596/1000 = 2.500 |
| Noto Naskh Arabic | 34.06 pt | **1.703** | font hhea 1069/-634/1000 = 1.703 |

The spec named this as its falsifier F1 and could not take it; at 1.18 em it predicted no fire, at
its assumed 2.10 em it predicted +1 233. The measured 2.500 em is above both. Drive Doc
`1YvUvJeUAmFToQGZihfV-DXUQfvoGrMrKX7US40GF4fg`, kept, not deleted.

## Built, measured, compared

    python3 tools/p2w-bench/corpus-convert.py --force -j 6   -> 244 converted in 1.7 min, engine 76ea28c21e01ef34

    Prakashan_Print_Fidelity_Handbook   before            after
      Google pages                      11 (refused)      10  = source
      Google checks                     27/47             28/47
      01_page_count                     render 11          render 10, ok: true
      LibreOffice pages                 10                10

Both renderers at the source's own count. Google is the primary number and it moved.

## Regression

    python3 tools/p2w-bench/regress.py --check      -> PASS (docx: no document got worse; txt: none worse)

Five documents changed `word/document.xml`, and all five are the pass's own radius, not new:
`Prakashan_Print_Fidelity_Handbook`, `041122-Account_Opening_Form`,
`Account_Opening_Form_Fillable_filled`, `one-page-rotated-180-degrees`,
`table-across-page-break-repeated-header`. Recorded with `corpus-changed.py --record`: 5 changed,
5 to measure. 239 of 244 come back byte-identical, so their verdicts are still true of this engine.

The four multi-column documents the new charge pushes over budget (`annual-review-2col-uneven-columns`,
`newsletter-3col-header-footer`, `newspaper-2col-fullwidth-headline`, `63_three_column_brochure`) are
refused by the pass's own explicit-page-break gate and come back **byte-identical**.

## What this refutes, and what would overturn it

* Refuted: that the surplus is a *percentage* of the sheet (the `NEAR_BUDGET=0.95` rule, reverted
  19 Dec). 96.1 % overflows and 95.8 % does not.
* Refuted: that the surplus needs the cell's declared content only. On this document the content is
  *under* the declaration; the height is in the line box the declaration was not allowed to set.
* Would overturn it: a render of the patched bytes at 11 pages. Measured 10, twice-independent
  (Google export and this pod's `soffice`).
