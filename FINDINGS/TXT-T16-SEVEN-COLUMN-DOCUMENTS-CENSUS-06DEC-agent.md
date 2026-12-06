# t16_columns: the seven documents, and which guard refuses each - a census, not a theory

**06 Dec 2026 · fixer slot 14:00 IST · measurement only, engine at HEAD · every line below is a
`-Dp2w.gdbg=1` print from `TxtWriter.pageOrderByColumn` on the document named**

`txt-structure.py` on the current engine: **33 of 244 fail a structure check** - t15_page_width 22,
t16_columns 7, t17_token_split 5, t18_structure 2. The seven t16 documents, and the guard each one
stops at:

| document | guard that refuses it | the print |
|:--|:--|:--|
| report-2col-table-spanning-both-columns | **the table guard** | `[TBL]` |
| 68_journal_wide_table_spanning | **the table guard** | `[TBL]` |
| Prakashan_Print_Fidelity_Handbook | **the table guard, on 9 of its pages** | `[TBL]` x9 |
| 65_two_col_full_width_figure_caption | the absolute floor | `[NUM] right=4 left=43` |
| magazine-2col-pullquote-spanning | after the gutter, before `[RL]` | `[GUT] gutter=104.1 gap=117.5` |
| 315_gazette_notification | after the gutter, before `[RL]` | `[GUT] gutter=119.5 gap=183.1` |
| eq-mixed-06 | after the gutter, before `[RL]` | `[GUT] gutter=338.2 gap=12.3` |

## What this says

**Three of the seven are one line of code.** `pageOrderByColumn` opens with

    if (b instanceof PdfToWord.Table) return natural;

so a page that carries a table is never column-ordered at all, and the prose in the two columns
around the table is written interleaved - measured on report-2col, the .txt alternates left line,
right line, left line. The comment's reason is real: a `Table` block carries no y of its own, so it
cannot be sorted against the paragraphs. But the table's own cells do carry one -
`Table.CellPara.baseY` - so a table's top is recoverable when the page drew its cells as paragraphs,
and the paragraph segments above and below it can be ordered separately (the model already has
`Line.segment` for exactly this shape of page).

**The other four are not the gutter.** Each of them FINDS a plausible gutter - 104.1, 119.5, 338.2 -
and is refused afterwards. `65_two_col` is the absolute floor working as designed but on a real
two-column page: `rightLines=4` against a floor of 10, which the journal measurement put there to
protect a signature block. A page whose right column is four lines of prose is not a signature block,
so the floor needs the prose test the floor was meant to stand in for - `rightIsProse` already
exists and is already called two lines later.

## What was NOT done, and why

No change was made against this census. The slot had 20 minutes left when the census finished, and a
column change is one that must be measured on 244 documents before it can be committed (the same
rule that closed word placement this run). This is the lead, with the numbers attached, for a run
that has the conversion time.
