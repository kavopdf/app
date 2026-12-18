# The record panel IS written twice — and the row-ink dedupe that removes it adds four hairline rules

**18 Dec 2026, relay run, slot 12:22 IST. Attempt 9 on `page-count:Prakashan_Print_Fidelity_Handbook`,
`reverted`, moved 0 of 244, Google refusals 4 -> 4.**

## What was measured before any change

`gverify.py --report` on the tree engine `4c4ab5349244b4f2`, corpus built on this pod:

    244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
    refused (page count), both gates: google 4 of 244, libreoffice 0 of 244

`pagecount.py`:

    Prakashan_Print_Fidelity_Handbook   10  11  10  +1  p11:170w/23draw/41img  G-REFUSED

So STAGE A, and the only legal row is `[page-count]`.

## The defect, proved with an instrument rather than a reading

The 17 Dec finding named "the right panel is written twice, ~99 pt". A temporary
`-Dp2w.debugTables` print, run through `ConvertAll` on the one document, named the mechanism exactly:

    page 9 (the 10th sheet)
      findTables  T  x[40,555]  y[586,672] rows=4   the revision record            (correct)
      findTables  T  x[307,555] y[158,429] rows=6   DATE OF ISSUE/27 November 2026 (the box)
      rowPass     R  x[39.7,406] y[168.8,265.5] rows=8  DOCUMENT TITLE            (the grid)

The page draws `CLASSIFICATION` **once** (`pymupdf` word census on the source PDF: 1 occurrence).
The .docx wrote it **twice**: table 9/10 (the 2-column grid, correct) and table 11 (the tall
right-hand box, 4 label/value rows + an empty row + the seal caption), 8,865 tw of duplicated flow
on a sheet whose budget is 16,836 tw.

Why the existing guard misses it: the box and the grid each own part of the other. The grid runs
100 pt further left than the box; the box 150 pt further right. Neither contains the other, so the
`containsAnother` rule cannot fire, and the 50 %-of-the-smaller overlap test at the candidate stage
reads **27 %** (9,573 of 35,431 pt²) and calls them different tables.

## The change that was built and measured

A row-level version of the rule the model already carries for glyphs — *ink is drawn once*:

* `Table.rowClaimed` — the glyphs each row writes, by identity (built from `buckets` in
  `findTables`, and from `coveredLines` in `rowTables` when the model's row count equals the run's).
* after `tables = solid;` — a row whose **every** glyph is already claimed by **another** table is
  not written again. A row with any glyph of its own keeps it, so the box keeps its seal caption.

Measured on the full corpus, both legs:

| | HEAD `4c4ab534` | row-ink dedupe `327850d2` |
|---|---|---|
| documents whose .docx text changed | — | **1 of 244** (Prakashan) |
| tokens lost on that document | — | 8, and they are the duplicate: `CLASSIFICATION`, `Confidential — specimen`, `DATE OF ISSUE`, `27 November 2026`, `TIME, IST`, `11:42`, `REVIEW DUE`, `26 November 2027` — each still present **once** |
| tokens lost on the other 243 | — | **0** |
| LibreOffice pages, Prakashan | 10 | **10** |
| Google pages, Prakashan | 11 | **11** |
| Google pages, the four refusals | 12 / 12 / 11 / 2 | **12 / 12 / 11 / 2** |

The Google numbers are `gpage.py --tag p2w-rowink-18dec-relay --suffix rowink`, four documents,
20 Drive calls, on the patched build's own .docx.

**It clears nothing.** The refusal count is 4 before and after. The duplicated table was 8,865 tw
of *declared* flow, but Google re-lays the page and the four duplicate rows were already inside its
10th sheet: the overflow is not this table.

## Why it was not landed

`regress.py --check` refused it:

    Prakashan_Print_Fidelity_Handbook: w:drawing 506 now, the mark has 502 for this document
    REFUSED. This commit would land a regression or an unmeasured engine.

The four extra drawings are `wp:anchor` shapes 3,168,000 x 6,350 EMU — full-width hairlines, one
per dropped row. Dropping a row from a table whose rows the page separated with a rule makes the
writer emit that rule as a body-level anchored shape instead of a row border. So the change trades
four duplicate rows for four stray rules: a document that draws ink the page never drew, which is a
document getting worse however the page count reads. The change was reverted, the engine rebuilt,
the corpus reconverted, and all 244 .docx verified text-identical to the HEAD build (0 of 244
differ).

## What the next run should know

* **The duplicate is real and it is still there.** `CLASSIFICATION` appears twice in Prakashan's
  .docx and once on the page. Any arm that removes it must also stop the row separator becoming a
  body anchor — the row-ink test alone is not enough.
* **The row-ink machinery is the cheap half and it is written down here**: `Table.rowClaimed` +
  the post-`solid` row test. It is 40 lines and it is exact (identity, no threshold). It is worth
  re-applying together with a rule that keeps a dropped row's separator inside the table.
* **Prakashan is not 1 page over on this construct.** Removing the whole duplicated panel moved the
  Google page count by 0. The named next arm on Prakashan — the `PdfToWord.java:1111` row pass —
  should be judged on the pages it recovers, and this measurement says the panel is not one of them.
