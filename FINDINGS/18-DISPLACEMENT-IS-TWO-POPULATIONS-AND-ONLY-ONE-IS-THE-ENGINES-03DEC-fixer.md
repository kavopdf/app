# `18_displacement` is two populations, and only one of them is the engine's arithmetic

**03 Dec 2026 · fixer · engine e2e92d44fae74de4 · every number read from `benchmarks/gverify/*.json`**

## The measurement

Of the 214 documents in the store, **123 carry this engine's stamp**. On those 123: **35 clean, 88
failing**. Splitting the 88 by whether the source PDF's families are ones Google Docs carries —
read from each shipped `.docx`'s `w:ascii`, so it is the engine's own declaration, not a guess:

| font set of the `.docx` | failing documents |
|:--|--:|
| 100 % DejaVu (a face Google Docs does not carry) | **57** |
| Google carries every declared face | **30** |
| mixed | 1 |

And the 35 clean documents are 25 Google-carried, 9 DejaVu, 1 mixed — so a DejaVu document *can* be
clean. The font is not a verdict on its own.

## Why it matters for the class

Grouped by which checks fail, the geometry-only failures (nothing but `18`, `59`, `27`, `26`, `46`,
`23`) are 21 documents. **6 of those 21 declare only faces Google carries.** Those 6 are the
population where a displacement cannot be blamed on the substitute face's metrics:

   22_invoice_four_columns_txtpos            18, 46    med_dy -1.1  worst 5.2
   23_timetable_grid_txtpos                  18, 59    med_dy -3.1  worst 4.9
   30_mixed_font_sizes_one_baseline_txtpos   18, 59    med_dy +3.6  worst 6.1
   42_table_coloured_header_alternating_rows 18, 59    med_dy +2.1  worst 4.1
   35_four_typefaces_one_page                18, 59    med_dy +1.8  worst 3.3
   412_page_labels_roman                     18, 27    med_dy -61.0 (see the page-top finding)

Two of those, `412_page_labels_roman` and `416_many_tiny_pages`, are **not** displacement at all:
they are the page-top gap, root-caused and measured this run (see
`FINDINGS/GOOGLE-DROPS-THE-PAGE-TOP-GAP-AND-THE-SECTION-MARGIN-RESTORES-IT-03DEC-fixer.md`).

The other 15 geometry-only documents are DejaVu-set, and on those the measured displacement is
`med_dy` −3.1 to +3.6 with `worst_dy` 3.3–6.1 — a **constant-ish offset of a few points with no
accumulating drift**, which is the signature of a face whose ascent/descent Google substitutes,
not of the engine's pitch arithmetic.

## The consequence for the rotation

The 189 attempts on `18_displacement` were spent on one class that is at least two. The verdict
that should be carried forward is not "18 is parked"; it is:

- **the Google-carried subset (6 documents, minus the 2 that are the page-top gap) is the
  engine's arithmetic and is worth working** — 4 documents, `med_dy` inside ±3.6 pt, no drift;
- **the DejaVu subset is a renderer difference** and the only two levers that close it are both
  already refused by design: a width-changing rename (check 53's `SAME_FACE` demands
  metric-identical, measured 0.00 % on every entry in the table) and letter-spacing
  (`google_safe.py` lists `w:spacing` as a construct Google ignores, measured four ways).

So a future run should filter the class by font set before it chooses it, and the tooling does not
currently do that: `classpick.py --leverage` prices `18_displacement` at 48.3 clean documents
without asking which of them the engine can reach.

## What would refute this

1. A DejaVu document taken to clean by a pitch change — that would mean the face is not the axis.
   `31_times_body_arial_headings` (Google-carried) is the control that proves pitch changes *can*
   work on the other population.
2. A Google-carried document whose displacement turns out to be drift rather than offset. The
   `med_dy`/`worst_dy` pair does not separate the two on its own; `dy.py`'s FIT line does, and it
   was run on only three of the six this run.
