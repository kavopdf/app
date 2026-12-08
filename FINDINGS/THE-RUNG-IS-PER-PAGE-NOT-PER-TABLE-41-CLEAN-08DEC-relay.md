# The pitch rung is a PAGE repair, not a TABLE repair — 41_coloured_headings_white_bg 14.14 → 0.00

**08 Dec 2026 · relay · engine 01f7eb2e40ff3ced (docx 3f5f2f706bb6d2ce)**

Row 1 of `pending.py`: `regression:41_coloured_headings_white_bg`, attempt 5 of 5.

## What was measured

The document is one page with **three stacked price tables** (4, 5 and 3 rows) at an 18.00 pt
row pitch. HEAD declares every row `w:trHeight w:val="350" w:hRule="atLeast"`.

Line-by-line, source vs our render (`fitz` line tops, matched by text):

    src top 181.09  our top 182.00  d +0.91   Groundnut oil, wooden ghani, 1 litre
    src top 199.09  our top 199.50  d +0.41   Coconut oil, virgin, 500 ml
    src top 217.09  our top 217.00  d -0.09   Sesame oil, cold pressed, 1 litre
    src top 235.09  our top 234.50  d -0.59   Mustard oil, kachi ghani, 1 litre
    ...
    src top 451.09  our top 447.50  d -3.59   Turmeric powder, Salem variety, 250 g
    src top 798.76  our top 792.50  d -6.26   Prakriti Organic Farms  •  Price list 2025-26

Our row pitch is **17.50 pt** where the page drew **18.00 pt** — every row 0.50 pt short
(`ROW_RUNG_UNDER_TW`), and the shortfall is a running sum: **12 runged rows × 0.50 pt = 6.00 pt**,
measured **6.26 pt at the running footer**. `share@5px` 14.14 %, `18_displacement`.

## The measurement that names the cause

The rung is a declaration trick for Google's staircase, and `ROW_RUNG_MAX_ROWS` bounds it at ten
rows **of one table** ("5 pt / 0.5 pt per row is ten rows"). Each of the three tables here is
4/5/3 rows, so no table trips the bound — but the **page** carries twelve runged rows, and the
page's foot is where the metric looks.

Post-processing the docx to change the declaration, nothing else:

| declaration                          | runged rows | drift at foot | share@5px | problem |
|---|---:|---:|---:|---|
| HEAD: all 12 rows `350`               | 12 | 6.00 pt | **14.14** | content-present-wholly-displaced |
| 9 rows `350`, 3 rows `360`            |  9 | 4.50 pt | **7.93**  | content-present-wholly-displaced |
| 4 rows `350`, 8 rows `360`            |  4 | 2.00 pt | **0.00**  | **none** |
| all 12 rows `360` (no rung at all)    |  0 | 0.00 pt | **0.00**  | **none** |

So the loss is linear in the number of runged rows **on the page**, the tolerance is crossed
somewhere between 4 and 9 rows, and four runged rows on this page is clean.

## The change

`Ctx.rungTablePageNo` — the page on which a table last took the rung. The row loop takes the rung
only when no other table on this page already has. Captured before the row loop so every row of
the same table sees one answer.

This is the smallest rule that states the reading, and it is **not** a class rule: it says the
rung repairs a page's staircase, so it may be applied once per page. `71_invoice_space_aligned_no_rules`
(one table, ten runged rows, 42/42 in Google *because* of the rung) is untouched; this document,
which stacks three tables, takes it on the first only.

## Corpus, full, engine 01f7eb2e40ff3ced

    244 converted, 243 scored, .txt restamped 244
    improved 1, worse 0
    41_coloured_headings_white_bg   14.14 -> 0.00   content-present-wholly-displaced -> none
    mean share@5px 5.765 -> 5.707
    docx: no document got worse, and no new one joined the debt
    txt : no document worse than baseline
    PASS - nothing got worse in both formats, and the table matches this engine

## What is NOT proven

**The Google leg is blind on this engine.** The last Google result for this document is
`page_count_refused` on engine `7937e17cfa17d32a`, superseded by `41/42, 18_displacement,
med_dy -4.3, worst_dy 8.58` on `ea8e0248`. HEAD's own commit (9bd8886fb) records the no-rung form
of these same rows as **42/42, 3.1 pt worst** in Google, which is what this change restores — but
that is the previous run's measurement of a neighbouring engine, not a measurement of this one.
The next gverify pass should collect `41_coloured_headings_white_bg` and confirm 42/42.

## Why attempts 1 and 2 missed it

Both were **per-row guards** on `rungRepairs()` — they asked "is this row laid too tall?" and
narrowed the test until it fired on fewer rows. Neither asked **how many rows on this page are
already paying**, so neither could see a table that is individually innocent and collectively
six points out. The unit of the defect is the page, and both attempts measured the row.
