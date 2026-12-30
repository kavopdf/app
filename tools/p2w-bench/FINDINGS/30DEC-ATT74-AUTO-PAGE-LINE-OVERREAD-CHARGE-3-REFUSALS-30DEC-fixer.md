# attempt 74 (30 Dec) — the auto-page line over-read charge; 3 documents become page-count refused

Stage C, class `18_displacement`. Engine at HEAD `617f6a1e08ffe11c` before and after. Nothing landed:
`regress.py --check` would refuse three new page-count refusals. The engine was reverted.

## The defect found (sub-agent, 30 Dec)

`spacingTw` reads `w:line` as twips whatever `w:lineRule` says. On a page the auto-page rewrite has
re-laid (`ctx.autoPage`), the writer emits `w:line="240" w:lineRule="auto"` and the reader lays the
face's own line box (`AUTO_LINE_EM` = 1.15, or the measured per-face box), not 12 pt. For type below
~10.4 pt the model therefore charges 240 twips a line for a box of 146-207: on
`334_patent_document` 28 lines of 6-8 pt, +1621 twips (81 pt) of phantom page height, the model at
17268 tw against a 16836 budget, the squeeze ladder re-laying the sheet at f = 0.97146, and the
paragraph `Dated this 18th day of March 2024.` landing at 760.35 where the page drew 781.89 -
Google 18_displacement, -25.93 pt (its ONLY failing check, n_out 2 / budget 2, tail clause only).

## The change measured

`pageSpacingTw(pg, ctx.autoPage)` = `spacingTw(pg) - autoLineOverTw(pg)`, where `autoLineOverTw`
sums, per top-level auto paragraph with a measured face, `max(0, line - round(line/240*em*size*20))`
(`autoBoxEm`: DejaVuSerif 1.2002, DejaVuSans/Mono 1.215, Liberation Serif 1.1517, Liberation Sans
1.1509, Times New Roman 1.1517; an unmeasured face contributes 0). Used at the ten
`spacingTw(pg)` call sites in the page loop. Engine `0119f42cbed82d77`, 244/244 converted,
**35 of 244 `word/document.xml` moved**, all 35 measured in Google and LibreOffice (release
`p2w-att74-autoline-30dec`, suffix `att74autoline30decA`).

## Google, before -> after (only the documents that changed)

| document | before | after | |
|---|---|---|---|
| `300_prescription_rx` | 45/47 ok | **page_count_refused** (2 pages for 1) | REGRESSION |
| `332_bom_on_drawing` | 44/47 ok | **page_count_refused** | REGRESSION |
| `52_one_cm_margin_wide_body` | 40/42 ok | **page_count_refused** | REGRESSION |
| `334_patent_document` | 41/42 | 40/42 | lost `59_shape_anchor` |
| `382_architecture_diagram` | 40/42 | 39/42 | lost `59_shape_anchor` |
| `350_question_paper` | 39/42 | 40/42 | +`23_line_pitch` |
| `academic-paper-ieee-2col-abstract` | 39/47 | 41/47 | +`23_line_pitch`, +`26_text_overlap` |
| `journal-2col-with-footnotes` | 38/42 | 39/42 | +`23_line_pitch` |
| `table-inside-two-column-page` | 45/47 | 46/47 | +`23_line_pitch` |

LibreOffice: 16_right_aligned and 22_invoice_four_columns gain `18_displacement` (41/42 -> 42/42),
334 40/42 -> 42/42, 340 39 -> 41, 343 +`59_shape_anchor`, 394 40 -> 41 (+18), 403 39 -> 41, 55 40 -> 42,
373 47/47 -> 45/47 (lost `18_displacement`, `59_shape_anchor`), 350 lost `23_line_pitch`.

## What it proves

The over-read is real and its size is exactly `240 - em*size*20` twips a line. But on the three
documents that became refused the squeeze the correction removes was **the only thing keeping the
page on one sheet**: with the phantom height charged, the model squeezed every gap by ~2.9 % and the
renderer answered one page; with it corrected the model believes the page fits, writes the gaps
unscaled, and Google answers two pages. So the correction needs a scope that keeps those three
squeezed - and the over-read alone does not name them: all three are ordinary auto-rewritten pages
with sub-10.4 pt type, the same shape as the 32 that did not refuse.

What is left for a later run: a scope keyed on the *real* page height rather than the model's -
e.g. charge the auto line at the face's box only when the page's exact sum already clears the sheet
(no squeeze is being applied), or make the squeeze ladder fall back to the uncorrected sum when the
corrected one would unsqueeze a page that needed it.

## Numbers this run leaves

- Engine unchanged: `617f6a1e08ffe11c`; corpus rebuilt at HEAD (244/244), 0 of 244 differ.
- Google clean 40 of 244, LibreOffice clean 76 of 244, refused 0/0, .txt 243 of 244 - no move.
- Attempt recorded in ATTEMPTS.json on `18_displacement` as `reverted`, moved 35, google 0.

## The margin scope tested after the revert (read-only, no new measurement)

The obvious narrowing — apply the correction only to a page whose corrected sum still has room —
does not separate the three refusals from the gain. `-Dp2w.debugFlow` on the patched build:

| document | writtenTw | budgetTw | ratio |
|---|---:|---:|---:|
| 300_prescription_rx (refused) | 15917 | 16836 | 94.5% |
| 332_bom_on_drawing (refused) | 11496 | 11904 | 96.6% |
| 52_one_cm_margin_wide_body (refused) | 10699 | 11904 | 89.9% |
| 334_patent_document (gained 18_displacement, lost 59_shape_anchor) | 15907 | 16836 | 94.5% |
| 382_architecture_diagram (lost 59_shape_anchor) | 12529 | 16836 | 74.4% |

300 and 334 sit at the same ratio and one refused while the other did not; 52 refuses at 89.9%
while 382 is fine at 74.4%. No margin threshold on the corrected sum separates them. The scope
would have to key on the real rendered page height, which the model does not have.
