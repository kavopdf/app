# 26 DEC — `defect-group-big:encoding` attempt 5/10: the t08 cell reader, and why the population drop attempt 4 was refused on is NOT a reader bug

**Run:** fixer, 26 Dec 18:32 UTC slot · **Row:** `defect-group-big:encoding` (4 -> 5 attempts) ·
**Outcome: REVERTED** · Stage B (Google refused 0 of 244, LibreOffice refused 0 of 244, snapshot 7 open).

## What attempt 4 left behind

Attempt 4 (26 Dec 16:53 UTC) dropped TxtWriter's re-told table rows: `Prakashan_Print_Fidelity_Handbook`
`t12_word_invention` 89 -> 0, and the .txt gate refused it on t08's **partner population 268 -> 263**
(`txt-gate/gate_compare.py:121`, "fewer partners can be judged").

The obvious reading is that the population rule is measuring .txt *formatting*: the 5 lost partners
(`DATE OF ISSUE`, `TIME, IST`, `11:42`, `REVIEW DUE`, `26 November 2027`, all page 10 at x = 306.1)
are still carried in the .txt — as the right-hand cell of a kept grid row — and t02 already reads
them there through `_txt_pieces_by_page` (t02 pairs 699 -> 706). t08 reads whole lines only
(`verify_txt.py` t08 block, `txt_seq = [(ln.strip(), _column(ln)) for ln in lines]`).

So this attempt tried the reader.

## The change (one file, verify_txt.py only)

`_t08_txt_seq(lines, src_by_text)` — the t08 sequence is built from the same cell split
`_txt_pieces_by_page` does for t02, but **gated on the baseline**: a multi-cell .txt line is read as
its cells only when every cell that resolves to exactly one source line sits on one source baseline
(`max(by) - min(by) <= 0.25 * max(size)`, half of TxtWriter's own `ROW_TOL = 0.5`). Any other line
stays a whole line exactly as at HEAD. Nothing else in t08 moves: `POS_TOLERANCE`, the uniqueness
guard, the column-agreement test, the LCS and the verdict are untouched.

## Measured — 244 .txt, `restamp_txt.py --run` on the patched tree

   244 scored | 0 documents newly clean, 3 newly failing, 241 unchanged

| document | HEAD partners / in_order | patched | verdict |
|---|---|---|---|
| 315_gazette_notification | 26 / 26 | 34 / 33 | pass -> FAIL |
| magazine-2col-pullquote-spanning | 38 / 38 | 40 / 39 | pass -> FAIL |
| report-2col-table-spanning-both-columns | 34 / 34 | 74 / 72 | pass -> FAIL |

6 documents improve (abstain -> judged): `bank-statement-5-pages`, `one-page-rotated-180-degrees`,
`table-across-page-break-repeated-header`, `table-with-rotated-header`, `text-held-twice-shadow-text`,
`very-long-single-column-table`. 2 lose partners: `26_footnote_marker_bottom_note_txtpos` 21 -> 20,
`27_two_column_left_short_txtpos` 33 -> 31.

The naive pieces reader (no baseline gate) is worse on the same three: 315 26 -> 34 (33 in order),
magazine 38 -> 39 (38), report-2col 34 -> 73 (71).

## Why it fails — the inversions are real

`315_gazette_notification`, bucket 50: the .txt carries `months", the words "one month" shall be` at
position 1 of the column where the source draws it at position 9 — the writer really does emit that
line out of order, and the whole-line reader could not see it because the line is a cell inside a
row line. Same shape on the other two. So the reader was not wrong; **t08 was blind to a real fault
on 3 documents**, and widening it makes .txt clean fall 242 -> 239.

**REVERTED.** `verify_txt.py` back to HEAD; `restamp_txt.py --report` 244 scored / 0 newly failing;
the state files restored. Tree carries no change from this attempt.

## What it proved for the next run

1. The t08 partner-population drop attempt 4 was refused on is **not** a reader defect. Fixing it
   that way costs 3 documents their t08 pass.
2. The t12 fix for Prakashan needs the writer's line order on those 3 documents fixed first — that
   is t08's own row, not this one.
3. Do not rebuild either the naive or the baseline-gated cell reader for t08.
