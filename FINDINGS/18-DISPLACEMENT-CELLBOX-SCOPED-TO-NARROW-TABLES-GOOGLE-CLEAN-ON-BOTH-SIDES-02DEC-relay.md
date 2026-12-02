# The cell-box rewrite, scoped to narrow tables, is Google-clean on both sides of the trade

**02 Dec 2026 · relay slot 21:13 → IST · engine `e3cd1f96ed3be97a` · patch kept, not landed**

## The question this run was handed

The 21:01 slot measured the unscoped single-line cell-box rewrite in Google Docs and refused it:
`390_wide_data_appendix` (19 columns, 650 pt, 399 half-row cells) went **44/47 → 43/47**, a Google
regression, so non-negotiable 3 stopped the landing. Its own recommendation was the narrower lead:

> "A version scoped by table width rather than by cell is untested and is where the next run should start."

## The predicate, and why these two numbers

Two static facts separate `390` from every table the rewrite helps, and both were measured, not picked:

- the 20 documents whose only stored Google failure is `18_displacement` are **all ≤ 10 columns**, and
  **19 of the 20 are ≤ 543 pt wide**;
- `390` is **19 columns / 650 pt**.

So the rewrite is bounded to `cols <= 10 && totalTw <= 12000` (12000 twips = 600 pt), read from the two
variables already in scope in `DocxWriter.table()` (`cols` at :6014-6016, `totalTw` at :6051-6052). No new
plumbing. Patch: `patches/18-displacement-CELLBOX-SCOPED-NARROW-TABLES-02DEC-relay.patch`.

Prediction, written before the render: `390` byte-identical and score-identical to its baseline, `74`
still 42/42.

## What was measured, in Google Docs

Built (`41 s`, engine `e3cd1f96ed3be97a`), corpus converted `214/214` in `1.5 min` at `-j 8`, then each
document uploaded → imported as a Google Doc → exported as PDF → `verify_google.py` against its source.

| document | baseline (engine `2d7332b4`) | this engine | failing checks |
|:--|:--|:--|:--|
| `74_balance_sheet_indented_subitems` | 41/42, fails `18_displacement` | **42/42 PASS** | none |
| `390_wide_data_appendix` | 44/47, fails `47_margins`, `59_shape_anchor`, `66_table_cell_width` | **44/47**, fails **the same three** | `18_displacement` still passes |

`390` is the document that refuted the unscoped patch, and on the scoped patch it is **check-for-check
identical to its own baseline**. The refutation is answered: the regression came from the wide grid, and
the wide grid no longer reaches the rewrite.

`74_balance_sheet` goes from failing to **clean in the renderer the user opens** — 42 of 42 applicable
checks.

The byte proof agrees. `w:line`/`w:before` census of the generated `.docx`:

    74_balance_sheet   30 cells 170/170 (half-row)   10 cells 328/12 (out of the rewrite's scope by
                                                     the pre-existing quarter-of-the-row bound)
    390                399 cells 7/253 (hairline)    - unchanged by this patch
    bus-timetable      165 cells 164/164
    price-list-2col    239 cells 164/164
    71_invoice         48 cells 180/180

## What is NOT measured, and it is the gate that decides

**The LibreOffice corpus pass and `regress.py --check` did not run in this slot.** The scoped patch fires
on the same six narrow tables the unscoped one did, so the known cost is expected to persist: the 04:24
slot recorded `+0.03` to `+1.71` share@5 on `71_invoice_space_aligned_no_rules`, `salary-slip-corporate`,
`purchase-order`, `600_reviewed_invoice_with_annotations`, `itr-computation-with-slab-table` and
`68_journal_wide_table_spanning` — all inside the 6.8 ratchet noise floor, none inside the commit gate's
zero tolerance. `rank.py` passed that engine; `regress.py --check` refused it.

That is the whole remaining question, and it is arithmetic, not a new idea: a full score pass is 28 min
and this slot had 21 left after the two Google renders. The next run's first work is
`score-slice` × 6 → `rank.py` → `regress.py --check` on this patch, and if the six still refuse, the
decision to make is whether a Google-clean document (`74` 41/42 → 42/42, and the same rewrite fires on
`71`, `bus-timetable`, `price-list-2col-dense`, `341`, `306`, `320`, `325`, `342`, `303`) may be paid for
with 0.03–1.71 share@5 in a renderer the user does not open.

## Two agents, and what they returned

Both were deployed in the first ten minutes. `delegate_task` still returns **inside the turn** — the
standing blocker is unchanged — but a tightly scoped question returns a usable answer in ~2 minutes, so
the shape that works on a scheduled run is two narrow questions, not two open ones.

- **A — the predicate above.** `18_displacement` is a per-page baseline displacement test,
  `tol = min(max(0.35·size, 1.5), 4.5)` pt, failing at `n_out > max(2, ceil(0.05·n))` or any single run
  beyond 2× its tolerance (`verify_google.py:6011-6130`). It measured every solo-18 document's table
  geometry with PyMuPDF: 19 of 20 are ≤ 543 pt / ≤ 10 columns, `390` is 650 pt / 19 columns. The
  predicate it recommended is the one implemented.
- **B — `60_text_column_right_edge`.** The check is a column right-edge over/underrun test
  (`RIGHT_OVERRUN 6.0`, `RIGHT_UNDERRUN 8.0` pt, `verify_google.py:2652-2976`). Its 5 solo documents all
  fire **UNDER** by 61–79 pt, and the engine has **no right constraint at all** for a left-aligned body
  line: `rightTw = 0` at `DocxWriter.java:4450`, reassigned only for centred and right-aligned lines. The
  shortfall is the face — DejaVu has no Google substitute of the same width — so an indent cannot touch
  it; the only construct left is extent-pinning (`w:ind w:right` + `w:jc="both"`), which has never been
  through Google. Worth 5 documents, and it is a second, independent lead.
