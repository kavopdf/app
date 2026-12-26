# 26 DEC — agent: the t08 partner-population rule is a false refusal in principle, and the pieces reader that would fix it is refuted on the corpus

Agent (Explore), read-only, deployed 18:37 UTC by the fixer run of the same slot.
Question: is the .txt gate's t08 partner-population rule a false refusal when a writer change
correctly removes a duplicated line, and what is the narrowest non-weakening change?

## Answer

**False refusal in principle.** The 5 partners lost when TxtWriter's re-told block is dropped
(`Prakashan_Print_Fidelity_Handbook` page 10, all at x = 306.1, bucket 64) are:

| source line | y |
|---|---|
| DATE OF ISSUE | 162.0 |
| TIME, IST | 190.1 |
| 11:42 | 200.0 |
| REVIEW DUE | 246.3 |
| 26 November 2027 | 256.2 |

The other 3 of the 8 deleted lines were never partners: `27 November 2026` is drawn twice on
page 10, `CLASSIFICATION` and `Confidential — specimen` also on page 1 (src_occ = 2, excluded by
the uniqueness guard at verify_txt.py:3112).

All 5 are still carried in the .txt as the right-hand cell of a kept grid row, at the same column
64 (`_txt_pieces_by_page`, verify_txt.py:2568) — coverage loss, not content loss. t02 already reads
them there (pairs 699 -> 706; the 7 gained pairs are all x = 306.14 / col 64).

## The proposed change — and why it did not land

`txt_seq` in the t08 block built from `_txt_pieces_by_page(lines)` (the reader t02 uses).
Predicted: Prakashan partners 268 -> 679 at HEAD, 263 -> 684 after the deletion (population grows,
gate passes), and a real inversion still fails.

**Refuted by measurement over the 244-document corpus (this run, engine in the tree):** the pieces
reader makes **3 documents newly fail t08_line_order** — `315_gazette_notification` (26 -> 34
partners, 33 in order), `magazine-2col-pullquote-spanning` (38 -> 39, 38),
`report-2col-table-spanning-both-columns` (34 -> 73, 71) — and 6 abstain -> judged. The inversions
are real (.txt bucket 50 of 315 carries `months", the words "one month" shall be` at position 1
where the source draws it at position 9). `.txt` clean would fall 242 -> 239.

The follow-up agent narrowed the reader on the source baseline (0.25 * size; a row line's cells are
read as cells only when every cell that resolves to one source line sits on one baseline). Measured
on the real corpus: **the same 3 documents still fail** (315 26 -> 34, magazine 38 -> 40,
report-2col 34 -> 74).

## Verdict

t08's whole-line reader is not wrong; it is blind to a real line-order fault on those 3 documents.
The population drop attempt 4 was refused on cannot be fixed in the reader. The Prakashan t12 fix
needs those 3 documents' .txt line order fixed first.
