# `defect-group-big:table` — is there one untried engine lever left?

26 Dec 2026 · agent, read-only · repo `kavopdf/app` shallow clone at `/scratch/work/CS`.
No engine built, no corpus converted, nothing edited in the clone, nothing committed or pushed.
The only files I wrote are in `/scratch/work` (two mutated copies of one `.docx`) and this report.

**Answer: none — every named engine lever on this row is refuted.**
There is no engine change that clears any of `62_table_columns`, `63_table_rows`,
`64_table_span_across`, `65_table_span_down`, `66_table_cell_width` on
`75_merged_header_cell_three_columns` — the only document failing `64` — without deleting the
table's own data. The `64`/`65` failure on that document is a false positive of the check's page
reader, proven on 19 Nov and re-measured by me today; the fix, if it is wanted, is on the
**check** side (`tools/p2w-bench/tablechecks.py`), not in the engine, and is a different owner
from this row.

---

## 1. What the row has already spent (5 of 10)

`tools/p2w-bench/ATTEMPTS.json` → `defect-group-big:table`: `"attempts": 5`, `"state": "open"`,
`"last_attempt": "2026-12-25T19:32Z"`. Five history entries, all `"outcome": "reverted"`:
2026-12-20 03:11, 03:14, 03:20; 2026-12-25 22:20; 2026-12-26 01:02.

`python3 tools/p2w-bench/findings-group.py --key table` → `table - 264 items, 25 patches,
landable=True, closed=False`.

## 2. The five checks, and what they actually read

`tools/p2w-bench/tablechecks.py:25-27` states the intent; the code is
`tablechecks.py:187-190`:

```python
187            rec["ok_across"] = (_row_cols(pr, rec["p_rows"])
188                                == _row_cols(dr, rec["d_rows"]))
189            rec["ok_down"] = (_col_rows(pr, rec["p_cols"])
190                              == _col_rows(dr, rec["d_cols"]))
```

- `_page_rects` (`tablechecks.py:67-71`) is the page's own rule lattice from `tablegrid.doc_tables`
  — rectangles, with no test of whether a rectangle is a *merge* or a *missing separator*.
- `_docx_rects` (`tablechecks.py:74-132`) rebuilds the `.docx` rectangles from `w:gridSpan` and
  `w:vMerge` (union-find at `102-105`).
- `62`/`63` compare column and row counts (`184-185`); `66` compares each cell's width to its page
  rectangle within `WIDTH_TOL_PT = 2.0` (`191-200`); any one bad table fails the check (`237-238`).
- **Nothing in 62-66 reads the render** — only the source PDF and the `.docx`.

So the engine can only move these five checks by changing the emitted grid — and the grid the
engine emits is the page's own rectangles (`DocxWriter.java:10127` `int mspan = hasSpans(t) ?
spanCAt(t, r, c) : 1;` and `10208-10217`, which take the span from `spanCAt` and the width from
`colTw`; `w:gridSpan` / `w:vMerge` are written at `10220-10223`).

## 3. `75_merged_header_cell_three_columns` — re-measured today, in my sandbox

The committed `.docx` **is** in the repository:
`tools/engine-verify/--help/75_merged_header_cell_three_columns.docx`. The store record
`benchmarks/gverify/75_merged_header_cell_three_columns.json` (engine `108b18688a15b3fc`) carries
`"restamp_proof": "grestamp.py: every zip entry of this document's .docx is identical between
f909929be1cbc03c and 108b18688a15b3fc"`, so that file is the render the stored verdict was taken on.

The source PDF is not in the repo; it is in the `corpus-v1` release asset `p2w-batch-1.zip`, which
I downloaded and extracted to `/scratch/work/corpus/` — read-only measurement, no engine build.

**What the committed `.docx` writes for the merged header cell** (`w:gridSpan` ×2, `w:vMerge`
restart ×2, continue ×2, `tblGrid` `[2800, 1320, 1320, 1320, 1240, 1240]`, 8 rows):

```
row 0: Depot  vm=restart  tcW 2800 | SCHEDULED gridSpan=3 tcW 3960 | "Fleet held Breakdowns" gridSpan=2 tcW 2480 vm=restart
row 1: (vMerge continue) tcW 2800 | Services | Km operated | Revenue (Rs. lakh) | gridSpan=2 tcW 2480 (vMerge continue)
row 2: Yeshwanthpur | 1,842 | 6,42,180 | 1,284.42 | 184 | 42
```

**Scored with the repo's own reader** (`tablechecks.checks_for(src, docx)`):

```
62_table_columns      (asked 1, bad 0, True)
63_table_rows         (asked 1, bad 0, True)
64_table_span_across  (asked 1, bad 1, False)
65_table_span_down    (asked 1, bad 1, False)
66_table_cell_width   (asked 1, bad 0, True)     width_worst 0.0
```

`64` fails at **exactly one row**, row 2:

```
page  row 2: [(0,0), (1,1), (2,2), (3,3), (4,5)]
docx  row 2: [(0,0), (1,1), (2,2), (3,3), (4,4), (5,5)]
```

rows 0, 1 and 3-7 are equal. `65` fails in columns 1, 2, 3, 4, 5: the page expects
`(0,0),(1,2),(3,3)…` in cols 1-3 and `(0,2),(3,3)…` in cols 4-5, the `.docx` has `(0,0),(1,1),(2,2)…`
and `(0,1),(2,2)…`.

The cause is one cell the page's lattice produced, `(0,4)-(2,5)` (page rects list, `spanR: 3`), and
in cols 1-3 three rects `(1,1)-(2,1)`, `(1,2)-(2,2)`, `(1,3)-(2,3)` (`spanR: 2`). The page draws no
rule at `y=160` in cols 1-5, so the lattice welds the header labels to the first data row and runs
the header band to row 2. The document's own caption says neither merge exists
(`FINDINGS/content-present-partly-displaced-spancheck-191535-ef30.md` §2 quotes it: "the depot
column and the last two columns are merged vertically across the two header rows"). Our
restart/continue placement is the placement the caption asks for.

## 4. The two candidate engine changes in the span family — I ran both, in a scratch copy

Both mutations were made on copies of the committed `.docx` in `/scratch/work` and scored with the
unchanged `tablechecks.py`. The clone was not touched.

| arm | what it changes | result |
|---|---|---|
| **A — split the fused header cell** (the one genuinely wrong thing in the `.docx`: `gridSpan=2` where the page has two columns) | rows 0 and 1 last cell → two cells `tcW 1240`, each `w:vMerge` restart/continue | 62 ok, 63 ok, **64 still FAIL**, **65 still FAIL**, **66 now FAILS** (`width_worst 62.0`: the page's rect at `(0,4)` is 124 pt, the split cell is 62 pt, and the new `(0,5)` cell matches no page rect → 999). **Gains nothing, loses 66.** |
| **B — write the geometry the check's lattice describes** (extend the `(4,5)` merge through row 2, merge `Services`/`Km operated`/`Revenue (Rs. lakh)` down into row 2) | `w:vMerge` restart/continue in rows 1-2, `gridSpan=2` on the row-2 cells | **all five pass** — and the words `1,842`, `6,42,180`, `1,284.42`, `184`, `42` are **gone from the table**. The check is satisfiable only by swallowing five data values. |

Arm A is the real defect and is not a lever: it cannot clear 64 or 65 and costs 66.
Arm B is the only `.docx` that turns 64 green and it deletes content — refused by OWNERSHIP §5
("Do not silence…", "no document gets worse") and it would fail the content checks instead.

This reproduces the 19 Nov finding's Experiments B/C/D (`content-present-partly-displaced-
spancheck-191535-ef30.md` §5) on today's tree and today's committed `.docx`.

## 5. The refuted list

| # | lever | verdict | what refutes it |
|---|---|---|---|
| 1 | `w:tcMar` 0 on all cell paragraphs | REFUTED | attempt 1, 20 Dec (Google row pitch unchanged, 19.15/18.90); `ATTEMPTS.json` history[0]; `FINDINGS/GOOGLE-CHARGES-0.75PT-PER-RULED-TABLE-ROW-…-20DEC-fixer.md` |
| 2 | `w:trHeight val=368 hRule="exact"` | REFUTED | same run — exact row height not implemented |
| 3 | `w:before="0"` in the cell paragraphs | REFUTED | same run |
| 4 | `w:line="1"` in the cell paragraphs | REFUTED | same run |
| 5 | `w:trHeight val=353 hRule="atLeast"` | REFUTED | same run — content binds |
| 6 | `w:tblBorders sz=2` / `sz=8` | REFUTED | same run — identical to HEAD's sz=4 |
| 7 | `w:tblBorders` all `nil` | REFUTED | same run — `med_dy 11.1→3.9` but `n_out 196→210`, `mobile-bill` gains `59_shape_anchor` |
| 8 | `nil` + `w:pBdr bottom` on all cell paragraphs (9th arm) | REFUTED | attempt 2, 20 Dec — 148 segments / 7 598 pt against the source's 29 / 14 797 pt |
| 9 | pre-table spacer v1 (`w:before` 172→31) | REFUTED | attempt 3, 20 Dec, reverted |
| 10 | `SPACER_SPEND_FRAC` 0.70→1.00 | REFUTED | corpus-wide: 131 documents, 3 better / 7 worse, net −4 Google checks (`THE-SPACER-SPEND-100-ARM-IS-REFUTED-ON-GOOGLE-20DEC-fixer.md`) |
| 11 | v2 spacer (`w:line` → 1) ungated | REFUTED | 21 Dec: 2 worse / 5 better / 1 newly clean, both losses `59_shape_anchor` |
| 12 | v2 spacer + anchored-picture gate | REFUTED | attempt 5, 26 Dec: +11 checks, −13, **3 new Google page-count refusals** (`FINDINGS/26DEC-TABLE-V2-SPACER-WITH-ANCHOR-GATE-11-GAINED-13-LOST-3-NEW-REFUSALS-26DEC-fixer.md`) — "the v2 spacer lever is closed" |
| 13 | `belowBucket` 12.75 pt declaration inside the 12.75 pt bucket | REFUTED | attempt 4, 25 Dec: 18 documents moved, 0 gained, 3 lost, displacement inside budget on none |
| 14 | `insideH` → `w:pBdr` row separators (22 Dec form) | REFUTED | `22DEC-THE-075PT-CHARGE-IS-INSIDEH-…-22DEC-fixer.md`: pitch right, `table-with-no-header-row` still fails, `370_offer_letter` loses a check |
| 15 | split the fused `Fleet held / Breakdowns` cell | UNTRIED, but **not a lever** | measured today, arm A above: 64 and 65 still fail, 66 is lost. Site: `PdfToWord` cell model (`cellMerge` at `PdfToWord.java:8691-8693`), not the vMerge emitter |
| 16 | write the page lattice's geometry into the `.docx` | UNTRIED, **wrongly satisfiable** | measured today, arm B above: all five pass, five values deleted |
| 17 | page-frame / page-edge rule filter in `PdfToWord.buildTables` (the 041122 form becomes a table) | REFUTED as written; its own row is `"state": "skipped"`, 5 of 5 | `22DEC-THE-PAGE-BORDER-IS-JOINED-TO-THE-FORMS-RULES-…-22DEC-fixer.md`: `regress.py --check` refused it — `w:drawing 6→19`, `wp:anchor 6→19` on `62_two_col_newsletter_pull_quote`, 49 documents unmeasured; `ATTEMPTS.json` `regression:041122-Account_Opening_Form` attempts 5, state skipped |
| 18 | three-term build (`insideH→pBdr` + spacer `w:before` + footer term) and the `line=240 auto` + top-margin form | UNTRIED as combinations, **not aimed at 62-66** | named in `24DEC-AGENT-TABLE-TXT-READ.md`; both target `18_displacement`, both carry a known cost (`370_offer_letter` loses `60_text_column_right_edge`); neither touches the grid |

## 6. Why no table check on any of the 15 documents would close the row anyway

`benchmarks/gverify/*.json`, all `"status": "ok"` rows: the documents failing 62-66 are 5 / 6 / 1 /
3 / 8, union **15** — and **all 15 also fail `18_displacement`**. The smallest failure set is
`333_datasheet_spec_tables` at 45/47 (`18_displacement`, `66_table_cell_width`). No document among
the 15 is one table check away from clean, so clearing one of these five checks on any of them
changes the clean count by zero.

## 7. The one thing I would take next — and it is not an engine lever

The `64`/`65` failure on `75_merged_header_cell_three_columns` is a **proven false positive of the
check's page reader**, and the proof is already in the tree on the engine side:

```java
app/src/main/java/com/kavopdf/app/engine/PdfToWord.java:8691-8693
8691        boolean[] cellMerge = new boolean[ncells];
8693            cellMerge[i] = cellBands.get(i).size() < cellCover[i];
```

a rectangle is a vertical merge only when its own glyphs occupy *fewer* row bands than the rows it
covers. `tablegrid.py` / `tablechecks.py:_page_rects` (`tablechecks.py:67-71`) makes no such test,
so a *missing separator* is read as a *merge*. Applying the same band test to the page side of
`tablechecks.measure` (`tablechecks.py:180-190`) would make 65 pass and leave
`table-with-merged-cells` passing (measured in the 19 Nov finding, §5).

OWNERSHIP §5 permits exactly this: *"If you believe a check is wrong, prove the false positive
first, then fix the check on that proof."* The proof exists (19 Nov finding, re-measured by me
today). **It is a measurement-side change, not an engine lever, it belongs to the measurer's
owner, and it would not move any document's clean count** (see §6). Under this row it is not an
attempt I can spend.

---

## What was read / run

- `tools/p2w-bench/OWNERSHIP.md` (read in full), §5, §4d.
- `tools/p2w-bench/ATTEMPTS.json` (`defect-group-big:table`, `regression:041122-Account_Opening_Form`).
- `python3 tools/p2w-bench/findings-group.py --key table` → 264 items.
- `tools/p2w-bench/verify_google.py:5181-5183` (the five ids), `tools/p2w-bench/tablechecks.py` (all 239 lines).
- `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`: `9127-9165` (`spanCAt`/`spanRAt`/`vMergeContinues`/`hasSpans`), `10120-10223` (row and cell emission), `9478-9482` (`tblGrid`).
- `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java:8691-8693`.
- `tools/engine-verify/--help/75_merged_header_cell_three_columns.docx` (dumped and scored).
- `benchmarks/gverify/75_merged_header_cell_three_columns.json`, and all `benchmarks/gverify/*.json`.
- `FINDINGS/content-present-partly-displaced-spancheck-191535-ef30.md` (full),
  `FINDINGS/26DEC-TABLE-V2-SPACER-WITH-ANCHOR-GATE-…-26DEC-fixer.md` (full),
  `FINDINGS/24DEC-AGENT-TABLE-TXT-READ.md` (full),
  `FINDINGS/22DEC-THE-PAGE-BORDER-IS-JOINED-TO-THE-FORMS-RULES-…-22DEC-fixer.md` (§1-6),
  `FINDINGS/26DEC-closA-01-FROZEN-ROW-CLOSABILITY-NONE-OF-THE-12-CLOSABLE-26DEC-agent.md` (table row).
- Commands run: `gh release download corpus-v1 -p p2w-batch-1.zip` → `75_merged_header_cell_three_columns.pdf`;
  `tablechecks.checks_for` / `measure` on the committed `.docx`; two scratch `.docx` mutations scored the same way.

## Open questions

None blocking. One thing this row cannot answer from the repository: whether the measurer's owner
wants the `tablechecks.py` page-side band test — the fix is proven but it is not the engine's to make.
