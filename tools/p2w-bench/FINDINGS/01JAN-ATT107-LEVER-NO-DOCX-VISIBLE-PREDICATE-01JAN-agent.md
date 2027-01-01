# 01 Jan 2027 — ATT107 (18_displacement, auto-line over-read): is there a DOCX-VISIBLE predicate that separates the winners from the losers?

**Answer: none found.** No single docx-visible quantity separates the three winners from the refusing and
check-losing documents, and the tightest two-term conjunction of docx-visible quantities that does
separate them **admits 147 of the 244 documents** (13 of the 33 documents the lever actually moves, and
40 of the 46 documents that are clean today). On top of that, **two of the winners are also on the loser
list** (`334_patent_document`, `itr-computation-with-slab-table`), so no predicate over any quantity —
docx-visible or not — can select the winners and exclude all losers.

Read-only research. Nothing in the clone was edited, committed or pushed; `benchmarks/gverify` was only
read.

---

## 0. The 33 moved documents: recovered, not read from a record

The finding names 9 of the 33 and no artifact in the repo stores the list. It was therefore **rebuilt**,
in a copy of the tree at `/scratch/work/CS-att107` (the clone at `/scratch/work/CS` was never edited),
by applying the lever exactly as the finding states it:

* `int autoTw = spacingTw(pg);` in the rewrite pass (`DocxWriter.java:3531`) followed by
  `autoOverTw = autoLineOverTw(pg)` and
  `if (autoOverTw > 0 && autoTw > pageBudgetTw && autoTw - autoOverTw <= pageBudgetTw) autoTw -= autoOverTw;`
* `autoLineOverTw` / `autoLineOverOfParagraph` as the finding defines them: top-level `<w:p>` only,
  cells and text boxes skipped, `max(0, line - round(line/240 * AUTO_LINE_EM * maxSz/2 * 20))`,
  `AUTO_LINE_EM = 1.15`.

Commands: `bash tools/p2w-bench/corpus-fetch.sh` (244 PDFs) → `bash tools/p2w-bench/pod-prep.sh` →
`python3 tools/p2w-bench/corpus-convert.py --ensure -j 4` (244 .docx, engine `0bb317f05f7da4c8`) →
javac of the patched copy → `python3 /scratch/work/att107-convert.py` (`java ConvertAll <shard> <out>`).

**Measured: 33 of 244 `word/document.xml` differ** — the finding's number, and the 33 include all 9 named
documents. Two independent variants of the helper (per-paragraph clamp, and `line == 240` only) both give
33, with the same list.

**A trap worth recording.** Diffing the patched output against the corpus cache in
`/scratch/work/p2w/out` gives **72**, not 33: 46 of those 244 cached `.docx` are **not this engine's
output** — re-converting `303_discharge_summary` with the clone's own unmodified build gives
`word/document.xml` of 47202 bytes (`41429ffc5445`) against the cache's 46986 (`563212627245`), and the
clone's build reproduces 47202 twice. The `moved` count is only correct against a same-build control.
This was not investigated further; it does not touch the finding's 33, which the rebuild reproduces.

The 33 moved documents (roles from the finding):

|---|---|---|---|---|---|---|---|---|---|---|---|---|
| document | role | page-anchored shapes | drawings | top-level auto paras | mixed-size auto paras | source pages | Google pages | one page? | lowest source ink bottom (pt) | page room below lowest ink (pt) | page sum - budget (tw) | auto over-read (tw) |
| 334_patent_document | GAIN 18; LOST a check | 10 | 10 | 28 | 0 | 1 | 1 | yes | 783.57 | 58.32 | 432 | 1622 |
| boq-horizontal-rules-only | GAIN 18 | 33 | 33 | 33 | 1 | 1 | 1 | yes | 817.81 | 24.08 | 2097 | 2618 |
| itr-computation-with-slab-table | GAIN 18; NEW page-count refusal | 2 | 2 | 5 | 2 | 1 | 1 | yes | 969.15 | -127.26 | 245 | 316 |
| 041122-Account_Opening_Form | NEW page-count refusal | 2565 | 2565 | 349 | 0 | 9 | 9 | no | 843.44 | -1.55 | 12058 | 16739 |
| 332_bom_on_drawing | NEW page-count refusal | 58 | 58 | 9 | 0 | 1 | 1 | yes | 585.28 | 10.0 | 416 | 900 |
| 340_bill_of_lading | other moved | 56 | 56 | 20 | 1 | 1 | 1 | yes | 821.89 | 20.0 | 1084 | 1708 |
| 343_air_waybill | other moved | 46 | 46 | 13 | 2 | 1 | 1 | yes | 821.89 | 20.0 | 449 | 1102 |
| 34_monospace_document | other moved | 2 | 2 | 39 | 0 | 1 | 1 | yes | 808.43 | 33.46 | 937 | 1775 |
| 350_question_paper | other moved | 1 | 1 | 70 | 25 | 1 | 1 | yes | 837.32 | 4.57 | 2796 | 2966 |
| 353_admit_card | other moved | 70 | 70 | 21 | 3 | 1 | 1 | yes | 793.57 | 48.32 | 4 | 1167 |
| 382_architecture_diagram | LOST a check | 34 | 34 | 23 | 1 | 1 | 1 | yes | 585.28 | 10.0 | 145 | 1484 |
| 394_map_with_legend | other moved | 25 | 25 | 15 | 0 | 1 | 1 | yes | 821.89 | 20.0 | 810 | 1401 |
| 403_crossword_puzzle | other moved | 169 | 169 | 12 | 0 | 1 | 1 | yes | 793.45 | 48.44 | 503 | 1498 |
| 46_chart_coloured_labels_body_text | other moved | 24 | 24 | 28 | 1 | 1 | 1 | yes | 807.62 | 34.27 | 284 | 1202 |
| 55_sidebar_box_beside_body | other moved | 4 | 4 | 21 | 2 | 1 | 1 | yes | 807.62 | 34.27 | 94 | 925 |
| Account_Opening_Form_Fillable_filled | NEW page-count refusal | 2568 | 2568 | 340 | 0 | 9 | 9 | no | 843.44 | -1.55 | 10300 | 16739 |
| Prakashan_Print_Fidelity_Handbook | NEW page-count refusal | 499 | 499 | 71 | 20 | 10 | 10 | no | 841.89 | 0.0 | -1838 | 1929 |
| academic-paper-ieee-2col-abstract | other moved | 52 | 52 | 37 | 0 | 2 | 2 | no | 812.61 | 29.28 | 1156 | 2163 |
| admission-form-labels-left-boxes-right | other moved | 26 | 26 | 31 | 2 | 1 | 1 | yes | 823.35 | 18.54 | 875 | 1676 |
| admit-card | other moved | 14 | 14 | 12 | 1 | 1 | 1 | yes | 817.81 | 24.08 | 335 | 1000 |
| balance-sheet-and-profit-loss | other moved | 4 | 4 | 17 | 2 | 2 | 2 | no | 817.81 | 24.08 | -129 | 721 |
| bank-statement-horizontal-rules-only | other moved | 39 | 39 | 56 | 1 | 1 | 1 | yes | 817.81 | 24.08 | 2656 | 3321 |
| boq-tender-bill-of-quantities | other moved | 3 | 3 | 10 | 3 | 1 | 1 | yes | 817.81 | 24.08 | 163 | 721 |
| delivery-challan | other moved | 11 | 11 | 18 | 8 | 1 | 1 | yes | 817.81 | 24.08 | 247 | 1088 |
| form16-part-b | other moved | 6 | 6 | 26 | 6 | 2 | 2 | no | 817.81 | 24.08 | 215 | 992 |
| gst-invoice-multipage-item-table | other moved | 18 | 18 | 41 | 18 | 4 | 4 | no | 817.81 | 24.08 | 96 | 867 |
| gst-invoice-with-qr-code | other moved | 20 | 20 | 19 | 5 | 1 | 1 | yes | 817.81 | 24.08 | 471 | 1305 |
| journal-2col-with-footnotes | LOST a check | 2 | 2 | 56 | 15 | 1 | 1 | yes | 815.44 | 26.45 | 1336 | 2445 |
| mutual-fund-statement | other moved | 19 | 19 | 22 | 6 | 2 | 2 | no | 817.81 | 24.08 | 42 | 1017 |
| property-tax-receipt | other moved | 10 | 10 | 9 | 1 | 1 | 1 | yes | 817.81 | 24.08 | 155 | 777 |
| purchase-order | other moved | 5 | 5 | 20 | 5 | 1 | 1 | yes | 817.81 | 24.08 | 660 | 1402 |
| report-2col-table-spanning-both-columns | other moved | 2 | 2 | 37 | 1 | 1 | 1 | yes | 815.11 | 26.78 | 139 | 1051 |
| table-inside-two-column-page | other moved | 2 | 2 | 4 | 1 | 1 | 1 | yes | 817.81 | 24.08 | 184 | 292 |

(`page room below lowest ink` = source page height minus the lowest ink bottom of the page, minimum over
pages; `page sum - budget` and `auto over-read` are the **engine's own arithmetic** at the rewrite site,
not docx-visible — they are the lever's inputs, and are given for reference only.)

---

## 1. The predicate search

Universe: all 244 documents. Features taken from the HEAD-behaviour `.docx` (`word/document.xml` of a
same-build, same-session conversion) and, in a second pass, from the source PDF:

`n_anchor_page` (anchors with `relativeFrom="page"`), `n_anchor_pageV`, `n_anchor_pageH`, `n_anchor`,
`n_drawing`, `n_txbx`, `n_auto_paras` (top-level paragraphs carrying `w:lineRule="auto"`),
`n_auto_mixed`, `n_top_paras`, `n_tbl`, `docxml_len`, plus `src_pages` (one page or not),
`page_height_pt`, `lowest_ink_bottom_pt`, `ink_room_below_pt`.

Target: **winners** = `334_patent_document`, `boq-horizontal-rules-only`,
`itr-computation-with-slab-table`. **Losers** = the 5 new page-count refusals
(`041122-Account_Opening_Form`, `332_bom_on_drawing`, `Account_Opening_Form_Fillable_filled`,
`Prakashan_Print_Fidelity_Handbook`, `itr-computation-with-slab-table`) and the 3 that lost a check
(`334_patent_document`, `382_architecture_diagram`, `journal-2col-with-footnotes`).

**Obstruction, first.** The two sets **overlap**: `334_patent_document` is a winner (25.93 pt gap
repaired) *and* a loser (lost `59_shape_anchor`); `itr-computation-with-slab-table` is a winner (gained
`18_displacement`) *and* a loser (new page-count refusal). A predicate that admits the winners therefore
admits two losers. The strongest predicate that can exist is one that separates the winners from the
**6 disjoint losers**; that is what was searched for.

| search | 1-term separators | tightest 2-term conjunction | admits (of 244) | of the 33 moved | of the 46 clean |
|---|---:|---|---:|---:|---:|
| docx bytes only | **0** | `n_anchor_page <= 33.5 AND n_auto_mixed <= 2.5` | **147** | 13 | **40** |
| docx bytes + source PDF | **0** | `n_top_paras <= 33.5 AND lowest_ink_bottom_pt >= 783.51` | **139** | 21 | **29** |

Thresholds were cut between every pair of consecutive observed values, both directions, plus equality
terms — 935 single terms admit all three winners; 33 docx-only and 930 docx+PDF two-term conjunctions
admit all three winners and exclude the six disjoint losers. The tightest of each family is in the table;
the rest admit more.

**What the 147-admission predicate does on the corpus.** It admits 40 of the 46 documents that are clean
today (`17_three_column_widths_txtpos`, `18_centred_heading_left_body_txtpos`, the four `hand-note-*`
scans, …), 13 of the 33 moved documents (the three winners, plus `34_monospace_document`,
`394_map_with_legend`, `46_chart_coloured_labels_body_text`, `55_sidebar_box_beside_body`,
`admission-form-labels-left-boxes-right`, `admit-card`, `balance-sheet-and-profit-loss`,
`property-tax-receipt`, `report-2col-table-spanning-both-columns`,
`table-inside-two-column-page`) and rejects 20 of the 33 — among them all six disjoint losers, which it
does reject, at the price of the 147 admissions above.

**The guard the finding asked for does not exist either.** "A guard on the shape anchors": no threshold on
`n_anchor_page` keeps the winners — `<= 0` admits 16 documents and **excludes all three winners**
(they carry 10, 33 and 2 page-anchored shapes); `<= 10` still admits 123; `<= 33` admits 185. Attempt
112 measured the same rock from the other side (the gainers carried 0 and 14 drawings, the losers 24-456).

---

## 2. Statement

**none found.** No single docx-visible quantity separates the winners of attempt 107 from the refusing
and check-losing documents (0 separators over 20 features and every threshold). The closest miss is the
two-term conjunction `n_anchor_page <= 33.5 AND n_auto_mixed <= 2.5`, which does separate them but
**admits 147 of 244 documents**, 13 of the 33 the lever moves and 40 of the 46 that are clean at HEAD —
it is not a gate, and it cannot be one: `334_patent_document` and `itr-computation-with-slab-table` sit
on both sides of the line.

---

## 3. What was measured and what was not

Measured here, this session: the 244 `.docx` at HEAD (`0bb317f05f7da4c8`); the patched rebuild and its
33 moved documents; the 479 rewrite-page rows (`budget`, page sum, per-paragraph `line`/`maxSz`/mixed
flag) dumped by an instrumented copy at the same site; every feature in §1 for all 244 documents; the
Google verdicts read from `benchmarks/gverify/*.json` (244 `status: ok`, **46 clean**).

Not measured: Google was not re-rendered for anything — the verdicts are the committed ones, and the
"clean" set is that store's. The lever's own effect (which check each of the 33 gained or lost) is taken
from the finding, not re-derived. The 46 stale documents in the corpus cache were noticed, not explained.
