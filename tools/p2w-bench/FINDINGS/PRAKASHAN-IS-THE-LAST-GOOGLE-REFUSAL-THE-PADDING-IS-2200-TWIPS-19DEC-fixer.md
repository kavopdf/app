# PRAKASHAN IS THE LAST GOOGLE REFUSAL — the surplus sheet is section 06, and 2200 twips of row padding clears it

19 Dec 2026, fixer run that claimed at 11:58 IST. Row `00_page_count` (STAGE A). Engine in the tree
`76ea28c21e01ef34`. Every Google number below is Google's own export of the bytes named, one Drive
document per variant, through the documented route (`probe-docx.sh` -> Drive -> export PDF ->
`verify_google.py`). Every LibreOffice number is this pod's `soffice` on the same bytes.

## Where the surplus sheet is

`Prakashan_Print_Fidelity_Handbook`, source 10 pages, Google 11. Page by page, render against source:

    render                          source
    p1  620.9 ink  cover            p1  759.7
    p2  269.4      contents         p2  828.2
    p3  278.6      section 01       p3  828.2
    p4  499.8      section 02       p4  828.2
    p5  774.8      section 03       p5  828.2
    p6  172.1      section 04       p6  828.2
    p7  832.7      section 05       p7  828.2
    p8  817.3      section 06       p8  828.2
    p9  101.8      Arabic/RTL tail  p9  828.2
    p10 692.2      section 07       p10 828.2
    p11 835.0      section 08

The spill is at the end of **section 06, the multiscript table**: its tail (62 words, "Arabic · RTL /
Urdu, Arabic / Noto Nastaliq Urdu, Noto Naskh Arabic 142") lands on a sheet of its own, and every page
after it is one sheet behind. This is the same page `18DEC-PRAKASHANS-SURPLUS-SHEET-IS-SECTION-06`
named; what is new here is the dose that clears it.

## The declaration model cannot see it, and that is the whole problem

Every segment of this document measures UNDER its sheet by the fit's own model - the worst is
section 05 at 15194 tw against a 15850 tw budget, and section 06 at 15238 (96.1 percent). So
`page-fit.py` never fires on this document: there is no segment it calls over budget. The 3.9 percent
it cannot see is Google's wrap growth inside the cells - a multiscript cell at 1.75 em and 2.1 em
pitches lays taller than the writer measured it, and `w:trHeight hRule="atLeast"` lets it.

## The dose curve, measured on section 06 alone

Section 06's two tables carry **2346 tw of padding** - the part of each row's `w:trHeight` that is
above the row's own cell content. Dosed by shaving that segment and nothing else:

| shave on section 06 | Google | LibreOffice |
|--:|--:|--:|
| 0 (HEAD) | **11** | 10 |
| 339 tw - the amount the model's own arithmetic asks for | **11** | 10 |
| 2200 tw - the padding | **10 - the source's own count** | 10 |

So the padding is exactly what overflows, and the model's arithmetic is not enough.

## What was tried and REVERTED, and why

A `NEAR_BUDGET = 0.95` rule was written into `page-fit.py` - "a segment at or above 95 percent of its
sheet is over in Google, so shave its padding" - and it was **reverted in the same run**, on
measurement:

* it did **not** clear Prakashan: with the rule in, the rebuilt document rendered **11** pages
  (26/47), unchanged;
* it moved `one-page-rotated-180-degrees` from 42/47 to 41/47 on the same bytes;
* it changed the bytes of 4 documents for no gain on any of them.

A rule that does not reach its goal and costs a check is not a trade, it is a defect
(`OWNERSHIP.md` 4d). The tree was restored to `page-fit.py` at `25277d3` and the corpus rebuilt; the
restored build reproduces `447288bd42770edf` for Prakashan, which is the hash its store verdict
already describes.

## What the next run does

1. Do NOT re-try a percentage proximity rule. The dose above shows the threshold is not a fraction of
   the sheet - 96.1 percent overflows here and 95.8 percent (section 05) does not.
2. Charge the cell's WRAP, not its declaration: the model needs a text measurement (advance width of
   the run's own face at its own size against the cell's width) before it can see a multiscript cell.
   `PdfToWord` already has the glyph advances; the fit does not use them.
3. The measured shave to beat is 2200 tw on section 06, and it takes Google to 10 with LibreOffice
   unchanged at 10. Any model change must reproduce that number.

## A detector that is not stable, recorded because it is evidence

`one-page-rotated-180-degrees` at `word/document.xml` hash `07e585c34f3fd1a2` scored **42/47** on one
Drive render and **41/47** on another, with no byte difference between them. Both are in this run's
record. A check that moves on identical bytes is not a check a ratchet can trust; it is named here
and not acted on.
