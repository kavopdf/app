# Regression bisect — `10_stamp_as_image` and `80_gstin_pan_cin_ifsc_table`

**Repository** `https://github.com/kavopdf/app`, cloned with full history (7,010 commits).
**HEAD read** `a26b7322573d01ca39c5a26154ad2f31e1517174` (`a26b73225`, 2026-12-08 15:24 UTC, *"claim: fixer takes the slot"*), working tree clean, nothing built, nothing run, nothing pushed.

**Method.** Git only: `git log --follow`, `git log -p`, `git show`, `git blame`, `git merge-base --is-ancestor`. Every score below is read out of a committed CSV (`benchmarks/RANKING.csv`, `benchmarks/RANKING-BASELINE.csv`) or out of a committed `FINDINGS/` note that states it was measured; where a number comes from a note rather than from git, it says so. `share5` = share of text pixels more than 5 pt from where the source PDF put them, **lower is better**, so a rise is a regression.

---

## 1. The baseline the two numbers are judged against

Both figures in the brief are baseline rows in `benchmarks/RANKING-BASELINE.csv`:

| document | baseline row (verbatim) | share5 |
|:--|:--|--:|
| `10_stamp_as_image` | `12,10_stamp_as_image,clean,none,0.15,0.07,0.02,0.0,0.0,0.96,1.92,2.4,100.0,0,1,1` | **0.00** |
| `80_gstin_pan_cin_ifsc_table` | `148,80_gstin_pan_cin_ifsc_table,mixed,content-partly-lost,14.89,7.45,4.31,2.01,1.36,1.44,4.32,13.44,100.0,0,1,1` | **2.01** |

Who last wrote those rows, and what the history says:

| commit | date | what it did to these two rows |
|:--|:--|:--|
| `326c53103` | 2026-11-15 | first commit in which the values are `0.00` and `2.01` — the 15 Nov measurement |
| `a3fe72b4a` | 2026-11-16 | first commit of `RANKING-BASELINE.csv` itself ("committed from 8b0c6f0"); carries `0.00` / `2.01` |
| `0f55d9220` | 2026-11-17 | **the 15 Nov-state refresh** — re-sets the file to the measurement taken on the restored engine; both rows unchanged (`0.00` / `2.01`), line numbers only |
| `ed9fa2b52` | 2026-11-18 | re-sets the same values after the file had drifted to the 16 Nov engine; both rows unchanged |
| `3a2292157` | 2026-12-03 | **last physical writer of the `10_stamp_as_image` row** — re-rank only, value byte-identical |
| `586327f1e` | 2026-12-03 | **last physical writer of the `80_gstin…` row** — re-rank only, value byte-identical |

`git blame` confirms the two physical lines: `3a2292157` for `10_stamp_as_image` (line 151), `586327f1e` for `80_gstin_pan_cin_ifsc_table` (line 82). Neither blame commit changed a digit — they re-sorted the table when 22 and then 9 documents were added. **The value has not moved since 15 Nov.** So the baseline anchor used for the commit range is **`0f55d9220` (2026-11-17, "baseline is the 15 Nov state: 212 documents, all 212 exact, zero off")**, and every engine commit examined below is in `0f55d9220..HEAD`.

Today's values, from `benchmarks/RANKING.csv` at HEAD (measured on the engine in the tree, `cc0e28669`):

| document | share1 | share2 | share3 | **share5** | signature / problem |
|:--|--:|--:|--:|--:|:--|
| `10_stamp_as_image` | 29.00 | 19.91 | 14.30 | **5.90** | displacement / content-present-partly-displaced |
| `80_gstin_pan_cin_ifsc_table` | 22.71 | 14.41 | 9.73 | **5.41** | displacement / content-present-wholly-displaced |

---

## 2. Where the rise happened — every measurement commit, in order

`benchmarks/RANKING.csv`, the `share5` column, read out of each commit with `git show <rev>:benchmarks/RANKING.csv`. The `engine` column is `benchmarks/STATE.json`'s `engine` field at that commit (absent or `None` before 27 Nov). An arrow marks a change.

| commit | date | engine (STATE.json) | A `10_stamp_as_image` | B `80_gstin…` | subject |
|:--|:--|:--|--:|--:|:--|
| `7d784d158` | 2026-11-15 | `-` | — | — | benchmarks: validated displacement ranking, 210 of 211 documents ← |
| `af0f0de1d` | 2026-11-15 | `-` | 0.0 | 1.36 | benchmarks: instrument corrected, text axis added, pipeline documented ← |
| `326c53103` | 2026-11-15 | `-` | 0.0 | 2.01 | benchmarks: ranking now names the defect, not just its size ← |
| `1cd2ac341` | 2026-11-15 | `None` | 0.0 | 2.01 | benchmarks: baseline measurement 211/211 measured, 0 regressions |
| `9b5cfbdb5` | 2026-11-16 | `None` | 0.0 | 2.01 | real testing start to end of round 3: 8 bugs found and fixed |
| `568994f19` | 2026-11-16 | `None` | 0.0 | 2.01 | baseline: measure 213/213, 0 regressions |
| `8b0c6f040` | 2026-11-16 | `None` | 0.0 | 2.01 | baseline: measure 212/213 (1 exempt) - 92 defective, census committed |
| `506d5624c` | 2026-11-16 | `None` | 0.0 | 2.01 | fixer: the ratchet is on disk - 212 documents, 31 improvements, 0 regressions; s |
| `323260175` | 2026-11-17 | `None` | 0.0 | 2.01 | size: g.size is the text rendering matrix scale, not Tf (411_nested_xobject 48.6 |
| `0554e8caa` | 2026-11-17 | `None` | 0.0 | 2.01 | fixer: table-cell paragraph path - pieces trimmed with the grid, size from the t |
| `d68460094` | 2026-11-17 | `None` | 0.0 | 2.01 | A page's own folio is not table content |
| `fd40be18b` | 2026-11-17 | `None` | 0.0 | 2.01 | baseline: measure 213/213, 92 defective, 40 regressions (round 1) |
| `8d98f1fd8` | 2026-11-18 | `None` | 0.0 | 2.01 | ratchet: 212 documents compared, 0 regressions, 1 improvement - 415_inline_image |
| `228d9c1f9` | 2026-11-18 | `None` | 0.0 | 2.01 | fix(engine): continue the flow from the column table's real bottom edge |
| `5d3965a2a` | 2026-11-18 | `27eba5f` | 0.0 | 2.01 | the 15:30 fix was real and the ranking never heard about it |
| `c42204e1b` | 2026-11-18 | `27eba5f` | 0.0 | 2.01 | 416_many_tiny_pages read as PERFECT in the ranking, and it was never measured |
| `ef9eca663` | 2026-11-18 | `27eba5f` | 0.0 | 2.01 | three documents were called clean while missing characters |
| `139599fdf` | 2026-11-18 | `2945cb0+0e592953a0` | 0.0 | 2.01 | p2w fixer 19:07: per-row separator stroke - 33 documents better, 0 worse on 212, |
| `199d61198` | 2026-11-19 | `2945cb0+0e592953a0` | 0.0 | 2.01 | measure: four axes the table never had, and a gate that refuses to land a regres |
| `2756ccbcf` | 2026-11-19 | `2945cb0+0e592953a0` | 0.0 | 2.01 | measure: the four new axes, measured across all 213 for the first time |
| `4147d540a` | 2026-11-19 | `2945cb0+0e592953a0` | 0.0 | 2.01 | engine: a justified line is written justified - 7 documents newly clean, 0 worse |
| `4c6da6b13` | 2026-11-19 | `2945cb0+0e592953a0` | 0.0 | 2.01 | measure: the table re-measured against its own engine - ten rows were stale |
| `13518ff9b` | 2026-11-19 | `4147d54+1c919aeee9` | 0.0 | 2.01 | engine: a row split into two paragraphs no longer drags the page down with it |
| `6bff14440` | 2026-11-19 | `13518ff` | 0.0 | 2.01 | p2w: emit w:vMerge from spanR; a rectangle spanning rows is a merge only when it |
| `4e61dfd3d` | 2026-11-19 | `13518ff` | 0.00 | 2.01 | p2w fixer 20 Nov: the re-cut column row's top edge is the minimum over the colum ← |
| `ea9dfd710` | 2026-11-20 | `13518ff` | 0.00 | 2.01 | p2w fixer 08:50: a nested table clears the cell's anchor - table-inside-two-colu |
| `42bdcda27` | 2026-11-21 | `ea9dfd7` | 0.0 | 2.01 | p2w bench: full corpus pass on the column-edge engine - 213/213 measured, gate P ← |
| `65ba16444` | 2026-11-22 | `unknown` | 0.0 | 2.01 | baseline 22 Nov: measured the whole corpus from an empty pod on the live engine  |
| `477526bec` | 2026-11-22 | `unknown` | 0.0 | 2.01 | 18_displacement: land the spacer split - 4 solo documents now 42/42 in Google, L |
| `1779a130f` | 2026-11-22 | `unknown` | 0.0 | 2.01 | revert 18_displacement spacer split: it lands 4 documents and breaks 2 |
| `ff060d4c4` | 2026-11-22 | `unknown` | 0.0 | 2.01 | 18_displacement: spend the table gap only where the page has room - 3 documents  |
| `98be7c3c9` | 2026-11-22 | `ff060d4c+ff67cfd490` | 0.0 | 2.01 | 18_displacement: the spacer hairline was 20 tw, and Google lays 1/5 of w:line -  |
| `ab0e50c26` | 2026-11-23 | `98be7c3c+86d9281e6d` | 0.0 | 2.01 | p2w fixer 09:30: baseline 23 Nov - the whole corpus re-measured on the engine th |
| `b76991969` | 2026-11-23 | `5beb8b9d+71ec0fe4d4` | 0.0 | 2.01 | 00_page_count: land the column-page shape merge - 21 documents, 0 regressions |
| `85b8735ff` | 2026-11-25 | `b7699196+00e99cabf1` | 0.0 | 2.01 | fixer: foot-band four-site patch - anchored running foot becomes flowed text |
| `4c0273041` | 2026-11-25 | `b7699196+00e99cabf1` | 0.0 | 2.01 | measure: RANKING.csv rebuilt on the reverted engine - 212 of 212 measured, 203 r |
| `344aff13d` | 2026-11-26 | `aa496ebe` | 0.0 | 2.01 | report: relay slot 26 Nov 22:20 - docx table measured on aa496ebe (212/212), pag |
| `6582e6a76` | 2026-11-26 | `aa496ebe` | 0.0 | 2.01 | table: the gate's four refusals are four aa496ebe ghost rows, all four re-measur |
| `560986db8` | 2026-11-27 | `33863086+02d20ac38b` | 4.68 | 6.45 | corpus: re-measure all 213 documents on engine 33863086 (a05b20eb) - the first c ← |
| `984d4ca12` | 2026-11-28 | `fatal: not a git repository (or any parent up to mount point /)
Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).` | 4.68 | 6.45 | baseline: measure the full corpus from an empty pod (213/213) and publish the ce |
| `b78ac1bf5` | 2026-11-30 | `f6814b7a+051406e29d` | 4.68 | 6.45 | engine: revert the cell-before LINE_BASE change - measured as a 9-document regre |
| `71f3fe85b` | 2026-12-01 | `4fb03904` | 4.68 | 6.45 | fixer report: 01 Dec - annotation narrowing kept on a full cold-pod pass |
| `3e291f30d` | 2026-12-01 | `4fb03904` | 4.68 | 6.45 | corpus: 213/213 scored on engine 4fb03904, RANKING.csv republished, docx stamp e |
| `b66d1cbab` | 2026-12-01 | `00851c15+d2530663bb` | 4.68 | 6.45 | engine: rename DejaVu Serif to Libre Baskerville - 60_text_column_right_edge |
| `49afd2ea6` | 2026-12-01 | `4fb03904` | 4.68 | 6.45 | Revert "engine: rename DejaVu Serif to Libre Baskerville - 60_text_column_right_ |
| `ca5d8db3c` | 2026-12-02 | `49afd2ea` | 4.68 | 6.45 | corpus: 213/213 measured on e0388ef, table published and stamped; FINDINGS: the  |
| `bfc819012` | 2026-12-02 | `49afd2ea+773a720b1e` | 4.68 | 6.45 | engine: claim a glyph only when the writer painted it (t12 part A) - .txt 041122 |
| `3a2292157` | 2026-12-03 | `49afd2ea+773a720b1e` | 4.68 | 6.45 | ranking: 22 naye documents ke score, baseline ke saath |
| `586327f1e` | 2026-12-03 | `49afd2ea+773a720b1e` | 4.68 | 6.45 | corpus: koi document exempt nahi, 244 documents sab measured, Prakashan included |
| `89263eab0` | 2026-12-04 | `bfc81901+33e61f4bfa` | 4.68 | 6.45 | engine: bound a table's cumulative row excess, with a row-class ceiling |
| `db0f2c128` | 2026-12-04 | `accfd263` | 5.9 | 6.45 | baseline: 244 documents measured on accfd263, 1 exempt, 3 worse than the 2 Dec t ← |
| `ffa91ef07` | 2026-12-05 | `f4fc9555+63ce58d9b5` | 5.9 | 6.45 | p2w fixer 05dec: docx leg scored 243/243 on 80af8cbf (stamp earned); t13 reflow  |
| `3a0e60fcd` | 2026-12-05 | `8c2eef47` | 5.9 | 6.45 | gate: the carrier mark now says which engine it measured, and the docx table is  |
| `53cf32897` | 2026-12-06 | `74c75c8d+91290e68a4` | 5.9 | 6.45 | engine: a ticked checkbox the page DREW is a run at its own column (391 +8, 318  |
| `cbffaceac` | 2026-12-07 | `53cf3289+e35be78eb3` | 5.9 | 6.45 | 47_margins: a centred line is placed by w:ind, not w:jc, when the reader lacks t |
| `8b85bf6bc` | 2026-12-07 | `53cf3289+ccf8c35375` | 5.9 | 6.45 | engine: a ticked box is placed by a TAB STOP, not by 383 padding spaces (391 41/ |
| `3173ed08f` | 2026-12-07 | `8b85bf6b` | 5.9 | 6.45 | measure: merged engine re-measured on both legs - 243 docx scored on fcd536d1, 2 |
| `fa45d2bad` | 2026-12-07 | `eeab1df6+75fb573fde` | 5.9 | 6.45 | p2w fixer 07dec: rung refused on tables longer than the 5pt tolerance (10 rows) |
| `51bc70873` | 2026-12-07 | `9bd8886f` | 5.9 | 6.45 | bench: re-measure the whole corpus on engine 08755fe5 (243/243 scored, RANKING.c |
| `0d7d7a223` | 2026-12-08 | `9bd8886f` | 5.9 | 6.45 | table: RANKING.csv measured on c2fefda5 - the engine whose ledger is the reader' |
| `5d4d14de0` | 2026-12-08 | `1893242da+387d586090` | 5.9 | 6.45 | engine: revert the unmeasured page-ledger shave; docx table re-measured on b9590 |
| `94fb7fcc0` | 2026-12-08 | `1893242da+387d586090` | 5.9 | 6.45 | table: RANKING.csv measured on 2f7bfc8e - the engine with the anchor carriers fo |
| `7fe79a039` | 2026-12-08 | `6fc88ecea+3f78dfde1a` | 5.9 | 6.45 | engine: revert the auto-page construct - it cost 92 documents, not zero |
| `cc0e28669` | 2026-12-08 | `7fe79a039+478079fa46` | 5.9 | 5.41 | engine: a cell fills its row only when the shortfall is Google's, not the page's ← |


**The two rows of this table that matter:**

* the last commit carrying the baseline values is **`6582e6a76` (2026-11-26)** — `A = 0.00`, `B = 2.01`;
* the next measurement is **`560986db8` (2026-11-27 20:43)** — `A = 4.68`, `B = 6.45`.

`git log 6582e6a76..560986db8 -- '*.java'` returns **exactly two commits**, so the git-only bisect window for *both* documents is closed:

```
338630864 2026-11-27 engine: a single-line cell is written at its row's height, because Google lays the cell
8fb4f5035 2026-11-27 p2w fixer 27nov: table gap spent as w:before (70%), pitch-bound rows declared 10 twips under, ...
```

(`aa496ebe0`, the other 26 Nov engine commit, is an ancestor of `6582e6a76` but its `DocxWriter` was restored by `ee5a00d6f` — also an ancestor of `6582e6a76` — so it is not in the window.)

`560986db8` and `db0f2c128` are **measurement commits, not causes**: `560986db8`'s diff touches only `benchmarks/RANKING.csv`, `CENSUS.csv`, `CENSUS.md` and its message says the table was stale ("RANKING.csv was measured on d28ca751 and the tree is a05b20eb"). Naming either of them would be blaming the messenger.

---

## 3. Every commit in `0f55d9220..HEAD` that touched the Java engine (76 commits)

`git log --oneline 0f55d9220..HEAD -- app/` and `-- '*.java'` return the same 76 commits. `file:function` is the enclosing method of each diff hunk, recovered from the file at that revision.

| # | commit | date | subject | file:function | suspected for A / B |
|--:|:--|:--|:--|:--|:--|
| 1 | `5cd9e3387` | 2026-11-18 | DeviceGray images were carried out with alpha = luminance, so every dark pixel of a grey picture was tra… | `PdfToWord.java:drawImage, PdfToWord.java:collectImage` | — |
| 2 | `228d9c1f9` | 2026-11-18 | fix(engine): continue the flow from the column table's real bottom edge | `DocxWriter.java:columnPage` | — |
| 3 | `27eba5fb0` | 2026-11-18 | clip table rows that lie below the paper, instead of squeezing the page for them | `DocxWriter.java:table` | — |
| 4 | `139599fdf` | 2026-11-18 | p2w fixer 19:07: per-row separator stroke - 33 documents better, 0 worse on 212, open documents 91 -> 70 | `DocxWriter.java:table, PdfToWord.java:shapeParas, PdfToWord.java:markSideStrokes` | — |
| 5 | `e70a4e132` | 2026-11-18 | ReadingOrder is not in the shipping path, and its javadoc said it was | `ReadingOrder.java:?` | — |
| 6 | `1f549b877` | 2026-11-18 | the javadoc stated a corpus size as a current fact | `ReadingOrder.java:?` | — |
| 7 | `8e8fdd2f3` | 2026-11-18 | put the note in the tooling, not in the engine - ReadingOrder.java is back to its original | `ReadingOrder.java:?` | — |
| 8 | `57a050799` | 2026-11-19 | engine: two fixes, each proved on the whole corpus before landing | `PdfToWord.java:actualTextOf, PdfToWord.java:processTextPosition, PdfToWord.java:inside, PdfToWord.java:orderRuns` | — |
| 9 | `4147d540a` | 2026-11-19 | engine: a justified line is written justified - 7 documents newly clean, 0 worse | `DocxWriter.java:lineParagraph, DocxWriter.java:flowFromBox, DocxWriter.java:flowParagraph, DocxWriter.java:runXml, PdfToWord.java:copyForWrite, PdfToWord.java:dedupe, PdfToWord.java:ringPara, PdfToWord.java:toParagraphs, PdfToWord.java:buildPara` | — |
| 10 | `13518ff9b` | 2026-11-19 | engine: a row split into two paragraphs no longer drags the page down with it | `DocxWriter.java:put, DocxWriter.java:flowRow, DocxWriter.java:flowTopPt, DocxWriter.java:flowFromBox` | — |
| 11 | `6bff14440` | 2026-11-19 | p2w: emit w:vMerge from spanR; a rectangle spanning rows is a merge only when its text occupies fewer ba… | `DocxWriter.java:spanCAt, DocxWriter.java:table, PdfToWord.java:edgeIdx, PdfToWord.java:tableFromCells` | — |
| 12 | `4e61dfd3d` | 2026-11-19 | p2w fixer 20 Nov: the re-cut column row's top edge is the minimum over the columns, not the first non-em… | `PdfToWord.java:recutColumnBands` | — |
| 13 | `ea9dfd710` | 2026-11-20 | p2w fixer 08:50: a nested table clears the cell's anchor - table-inside-two-column-page 38.11 -> 35.87,… | `DocxWriter.java:table` | — |
| 14 | `98e7279eb` | 2026-11-20 | txt: end every numeric cell at one end column per table column (t13, 10 docs, 0 worse) | `TxtWriter.java:appendTable` | — |
| 15 | `c18ae1668` | 2026-11-20 | txt: snap a page's numeric paragraph lines onto one end column | `TxtWriter.java:write, TxtWriter.java:inOnly, TxtWriter.java:appendPara` | — |
| 16 | `0fc8b7e03` | 2026-11-20 | txt: one amount end column per page, not per table | `TxtWriter.java:write, TxtWriter.java:inOnly, TxtWriter.java:paraEndSnap, TxtWriter.java:appendTable` | — |
| 17 | `49cffd4c8` | 2026-11-20 | txt: a figure is measured where its own line was drawn, not from the welded cell box | `TxtWriter.java:tableEndSnap, TxtWriter.java:appendTable, TxtWriter.java:cellRight` | — |
| 18 | `7112d7664` | 2026-11-21 | engine: a layout column's edge is its LEFTMOST start, not the cluster mean | `DocxWriter.java:blockBottom, DocxWriter.java:rowColumnEdges` | — |
| 19 | `2d44a3a2e` | 2026-11-21 | p2w fixer 14:47: a line drawn more than once at one place is one line | `TxtWriter.java:write, TxtWriter.java:appendPara` | — |
| 20 | `462353f9f` | 2026-11-21 | t02_position: land the uprightIfPageIsUpsideDown patch, .txt-only by measurement | `PdfToWord.java:uprightIfPageIsUpsideDown` | — |
| 21 | `477526bec` | 2026-11-22 | 18_displacement: land the spacer split - 4 solo documents now 42/42 in Google, LO-neutral on all 16 | `DocxWriter.java:table` | — |
| 22 | `1779a130f` | 2026-11-22 | revert 18_displacement spacer split: it lands 4 documents and breaks 2 | `DocxWriter.java:table` | — |
| 23 | `ff060d4c4` | 2026-11-22 | 18_displacement: spend the table gap only where the page has room - 3 documents 42/42 in Google | `DocxWriter.java:put, DocxWriter.java:pageBody, DocxWriter.java:sectPrXml, DocxWriter.java:table` | — |
| 24 | `98be7c3c9` | 2026-11-22 | 18_displacement: the spacer hairline was 20 tw, and Google lays 1/5 of w:line - 22_invoice 41/42 -> 42/42 | `DocxWriter.java:table` | — |
| 25 | `5beb8b9da` | 2026-11-23 | engine: a page-positioned shape is a run in the paragraph that exists, not a paragraph of its own | `DocxWriter.java:pageBody, DocxWriter.java:pt, DocxWriter.java:shape, DocxWriter.java:shapeRun` | — |
| 26 | `b76991969` | 2026-11-23 | 00_page_count: land the column-page shape merge - 21 documents, 0 regressions | `DocxWriter.java:put, DocxWriter.java:pageBody, DocxWriter.java:columnPage, DocxWriter.java:pt, DocxWriter.java:shape` | — |
| 27 | `85b8735ff` | 2026-11-25 | fixer: foot-band four-site patch - anchored running foot becomes flowed text | `DocxWriter.java:gapCapTw, DocxWriter.java:flowRow, DocxWriter.java:flowFromBox` | — |
| 28 | `b6bfcb7b8` | 2026-11-25 | engine: page-top gap moves from w:before to w:pgMar w:top (18_displacement construct 2) | `DocxWriter.java:put, DocxWriter.java:documentXml, DocxWriter.java:sectPrXml, DocxWriter.java:flowRow, DocxWriter.java:cenEmit, DocxWriter.java:flowFromBox` | — |
| 29 | `11e0e4fcc` | 2026-11-25 | Revert "engine: page-top gap moves from w:before to w:pgMar w:top (18_displacement construct 2)" | `DocxWriter.java:put, DocxWriter.java:documentXml, DocxWriter.java:sectPrXml, DocxWriter.java:flowRow, DocxWriter.java:cenEmit, DocxWriter.java:flowFromBox` | — |
| 30 | `9f0a82073` | 2026-11-26 | engine: spend a refused page gap into w:before instead of w:line, and charge the 0.75pt row excess only… | `DocxWriter.java:put, DocxWriter.java:pageBody, DocxWriter.java:pageRows, DocxWriter.java:table` | — |
| 31 | `aa496ebe0` | 2026-11-26 | 18_displacement: the page-top gap moves from w:before into w:pgMar w:top | `DocxWriter.java:put, DocxWriter.java:documentXml, DocxWriter.java:sectPrXml, DocxWriter.java:flowRow, DocxWriter.java:cenEmit, DocxWriter.java:flowFromBox` | — |
| 32 | `ee5a00d6f` | 2026-11-26 | gate: restore DocxWriter to 9f0a8207, the engine both tables were measured on | `DocxWriter.java:put, DocxWriter.java:documentXml, DocxWriter.java:sectPrXml, DocxWriter.java:flowRow, DocxWriter.java:cenEmit, DocxWriter.java:flowFromBox` | — |
| 33 | `8fb4f5035` | 2026-11-27 | p2w fixer 27nov: table gap spent as w:before (70%), pitch-bound rows declared 10 twips under, gated on 5… | `DocxWriter.java:?, DocxWriter.java:table` | cleared for A (measured 0.00 on this engine) · not implicated for B |
| 34 | `338630864` | 2026-11-27 | engine: a single-line cell is written at its row's height, because Google lays the cell | `DocxWriter.java:table` | **A — origin (0.00→4.68)** · **B — origin (2.01→6.45)** |
| 35 | `99fefe2a6` | 2026-11-28 | txt: hoist a paragraph the model parked at the end back to its own top | `TxtWriter.java:write, TxtWriter.java:pageOrderByColumn, TxtWriter.java:appendPara` | — |
| 36 | `f6814b7a1` | 2026-11-29 | engine: cell-before deficit rule scaled by LINE_BASE (18) - corpus measured, no regression | `DocxWriter.java:table` | cleared — reverted by b78ac1bf5 |
| 37 | `b78ac1bf5` | 2026-11-30 | engine: revert the cell-before LINE_BASE change - measured as a 9-document regression on all 213 | `DocxWriter.java:table` | cleared — revert of f6814b7a1 |
| 38 | `4fb039045` | 2026-12-01 | engine: an annotation's words are page text only when a reader paints them | `PdfToWord.java:readPage, PdfToWord.java:appearanceStyle, PdfToWord.java:annotationRuns` | — |
| 39 | `5869af4e4` | 2026-12-01 | engine: name DejaVu Serif as Noto Serif - Google has no DejaVu and substituted Arial | `DocxWriter.java:faceName` | — |
| 40 | `00851c151` | 2026-12-01 | attempt: 60_text_column_right_edge -> lead (0 of None) | `DocxWriter.java:faceName` | — |
| 41 | `925d76b93` | 2026-12-01 | 18_displacement: a single-line cell that fills its row gets half the row as its box, not a hairline | `DocxWriter.java:table` | — |
| 42 | `5b0480b29` | 2026-12-01 | revert the 18_displacement foot-box change: the gate refuses an unmeasured engine | `DocxWriter.java:table` | — |
| 43 | `b66d1cbab` | 2026-12-01 | engine: rename DejaVu Serif to Libre Baskerville - 60_text_column_right_edge | `DocxWriter.java:faceName` | — |
| 44 | `49afd2ea6` | 2026-12-01 | Revert "engine: rename DejaVu Serif to Libre Baskerville - 60_text_column_right_edge" | `DocxWriter.java:faceName` | — |
| 45 | `bfc819012` | 2026-12-02 | engine: claim a glyph only when the writer painted it (t12 part A) - .txt 041122 and Account_Opening_For… | `PdfToWord.java:linePos, PdfToWord.java:readPage, PdfToWord.java:tableFromCells, PdfToWord.java:recutColumnBands, PdfToWord.java:recutPages, PdfToWord.java:rowTables` | — |
| 46 | `89263eab0` | 2026-12-04 | engine: bound a table's cumulative row excess, with a row-class ceiling | `DocxWriter.java:?, DocxWriter.java:table` | cleared for A (4.68 unchanged) · not implicated for B |
| 47 | `accfd2637` | 2026-12-04 | engine: the pitch rung is a table-level decision (+3 clean, 0 regressions) | `DocxWriter.java:?, DocxWriter.java:table` | **A — deepens (4.68→5.90), the hunk live today** |
| 48 | `0f1abfc79` | 2026-12-04 | TxtWriter: blank lines ka asli cause - pitch guess aur table lastY | `TxtWriter.java:write, TxtWriter.java:appendPara, TxtWriter.java:appendTable, TxtWriter.java:collectDeltas` | — |
| 49 | `5f025c389` | 2026-12-04 | PdfToWord: widget ka appearance text aur superscript marker ab .txt mein aate hain | `PdfToWord.java:readAnnotationAppearances, PdfToWord.java:toLines, PdfToWord.java:attachMarks` | — |
| 50 | `b8447c4a9` | 2026-12-04 | TxtWriter: ek row ek line - 55.8% se 87.3%, aur blank lines 68% kam | `TxtWriter.java:?, TxtWriter.java:write, TxtWriter.java:appendPara, TxtWriter.java:appendTable, TxtWriter.java:collectDeltas` | — |
| 51 | `f4fc95550` | 2026-12-04 | p2w: t12 tick is a ZapfDingbats code - and the engine was never rebuilt before it was measured | `PdfToWord.java:isJunk, PdfToWord.java:buildPara` | — |
| 52 | `ffa91ef07` | 2026-12-05 | p2w fixer 05dec: docx leg scored 243/243 on 80af8cbf (stamp earned); t13 reflow 2 newly clean, 0 worse | `TxtWriter.java:appendTable` | — |
| 53 | `b98fdb5d5` | 2026-12-05 | TxtWriter: superscript weld - mc2 ab ek line par, row format ke saath merge karke | `TxtWriter.java:?, TxtWriter.java:write, TxtWriter.java:paraEndSnap` | — |
| 54 | `2f2def0ed` | 2026-12-05 | TxtWriter: push-right "fix" galat tha - cell ko uske column par rakhne se 199 rows marte hain | `PdfToWord.java:copyForWrite, TxtWriter.java:write, TxtWriter.java:appendTable, TxtWriter.java:placeRow, TxtWriter.java:forwardRow` | — |
| 55 | `1d146cea8` | 2026-12-05 | t13: figure ko apni column wali line par bhejo (doc par 10/10), aur scope.py ka parser jo docx demand ba… | `TxtWriter.java:appendTable` | — |
| 56 | `1c39a8022` | 2026-12-05 | TxtWriter: line ab page se badi nahi ho sakti - 1,858 chars se 596 | `TxtWriter.java:write, TxtWriter.java:appendTable` | — |
| 57 | `f6ee71537` | 2026-12-05 | txt: column-interleaving fix - gutter needs lines on both sides, floor of 10 right lines | `TxtWriter.java:pageOrderByColumn` | — |
| 58 | `727e56230` | 2026-12-05 | Revert "txt: column-interleaving fix - gutter needs lines on both sides, floor of 10 right lines" | `TxtWriter.java:pageOrderByColumn` | — |
| 59 | `627669db9` | 2026-12-05 | txt: two-column reorder, with a third-column guard (landed) + regress: abstained row is not a pass | `TxtWriter.java:pageOrderByColumn` | — |
| 60 | `8c2eef470` | 2026-12-05 | txt: drawn marks landed - a tick is a stroked path, one X per ticked box; t12 carve-out measured (391 0/… | `TxtWriter.java:?, TxtWriter.java:write, TxtWriter.java:flush, TxtWriter.java:splice, TxtWriter.java:flushHeld, TxtWriter.java:appendPara, ConvertAll.java:?, ConvertAll.java:main, ConvertOne.java:?, ConvertOne.java:main` | — |
| 61 | `6fc993071` | 2026-12-06 | txt: t16 modal-edge test relaxes to 0.5 when the right column is prose (LANDED) | `TxtWriter.java:pageOrderByColumn` | — |
| 62 | `d36d27316` | 2026-12-06 | txt: weld a lone delimiter back onto the token it was cut from (t17 3 -> 0) | `TxtWriter.java:write` | — |
| 63 | `74c75c8d8` | 2026-12-06 | gverify ka txt half ab time-budget se chalta hai - fixed 60 ki jagah; corpus 244 ka hai toh 5 runs lagte… | `TxtWriter.java:pageOrderByColumn` | — |
| 64 | `53cf32897` | 2026-12-06 | engine: a ticked checkbox the page DREW is a run at its own column (391 +8, 318 +1, 0 regressions) | `DocxWriter.java:put, DocxWriter.java:pageBody, DocxWriter.java:flowFromBox, DocxWriter.java:table` | — |
| 65 | `cbffaceac` | 2026-12-07 | 47_margins: a centred line is placed by w:ind, not w:jc, when the reader lacks the face | `DocxWriter.java:flowFromBox, DocxWriter.java:flowParagraph` | — |
| 66 | `8b85bf6bc` | 2026-12-07 | engine: a ticked box is placed by a TAB STOP, not by 383 padding spaces (391 41/42 -> 42/42) | `DocxWriter.java:put, DocxWriter.java:flowFromBox, DocxWriter.java:tickMarks, DocxWriter.java:tickRuns` | — |
| 67 | `eeab1df6e` | 2026-12-07 | txt: a prose right column passes the modal-edge test at 0.5, not 0.8 - magazine-2col now passes t16 | `TxtWriter.java:pageOrderByColumn` | — |
| 68 | `fa45d2bad` | 2026-12-07 | p2w fixer 07dec: rung refused on tables longer than the 5pt tolerance (10 rows) | `DocxWriter.java:?, DocxWriter.java:table` | A — no (A unchanged at 5.90 after it) |
| 69 | `9bd8886fb` | 2026-12-07 | p2w fixer 07dec: the pitch rung is a repair only where the row is laid too tall | `DocxWriter.java:laidTw, DocxWriter.java:table` | A — no (A unchanged at 5.90 after it) |
| 70 | `d7449f4a7` | 2026-12-08 | engine: pitch-in-line, gated and off by default, fixes Google's page count | `DocxWriter.java:spacing` | — |
| 71 | `1893242da` | 2026-12-08 | engine: the page ledger is the reader's, so the shave can actually fire | `DocxWriter.java:fitPage, DocxWriter.java:documentXml` | — |
| 72 | `5d4d14de0` | 2026-12-08 | engine: revert the unmeasured page-ledger shave; docx table re-measured on b9590f65 | `DocxWriter.java:fitPage, DocxWriter.java:documentXml` | — |
| 73 | `a41da5c8f` | 2026-12-08 | engine: fold anchor carriers into one paragraph, as every other shape path does | `DocxWriter.java:pageBody, DocxWriter.java:stampBox` | — |
| 74 | `6fc88ecea` | 2026-12-08 | engine: the auto line box, scoped to the page that overruns Google | `DocxWriter.java:rungRepairs, DocxWriter.java:breakPage, DocxWriter.java:put, DocxWriter.java:documentXml, DocxWriter.java:flowRow, DocxWriter.java:cellWrapLines, DocxWriter.java:flowFromBox` | — |
| 75 | `7fe79a039` | 2026-12-08 | engine: revert the auto-page construct - it cost 92 documents, not zero | `DocxWriter.java:rungRepairs, DocxWriter.java:breakPage, DocxWriter.java:put, DocxWriter.java:documentXml, DocxWriter.java:flowRow, DocxWriter.java:cellWrapLines, DocxWriter.java:flowFromBox` | — |
| 76 | `cc0e28669` | 2026-12-08 | engine: a cell fills its row only when the shortfall is Google's, not the page's slack | `DocxWriter.java:anchorClampedHits, DocxWriter.java:table` | **B — partial repair (6.45→5.41)** |

Nothing in `app/` outside `engine/` moved in the window: every commit above touches `DocxWriter.java` (the `.docx` writer, which is what `share5` scores), `PdfToWord.java` (the PDF→model front end), `TxtWriter.java` (the `.txt` leg — cannot move `share5`), `ReadingOrder.java` (javadoc only, and not in the shipping path per `e70a4e132`), `ConvertAll.java` / `ConvertOne.java` (harness).

---

## 4. The culprit diffs

### 4.1 `338630864` — 2026-11-27 11:57 UTC — *"engine: a single-line cell is written at its row's height, because Google lays the cell"*

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, inside `table()`, the cell loop (+49 lines, no other engine file):

```java
                 // the row's height is therefore not the cells' business. Where the table has
                 // no row pitch at all (rowTwHere == 0, no trPr) a row of empty cells IS sized
                 // by its content, and a hairline there would collapse the row to nothing.
+                // A SINGLE-LINE CELL MUST FILL ITS OWN ROW, BECAUSE GOOGLE LAYS THE CELL.
+                ...  (49 lines of comment: the shortfall, the quarter-of-the-row bound,
+                     the four documents it was measured on)
+                int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
+                if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
+                        && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
+                    cellBeforeTw = rowHeightTw - cellBoxTw;
+                }
                 if (cell.isEmpty() && rowTwHere > 0) {
                     cellBoxTw = 1;
                     cellBeforeTw = 0;
```

**Behaviour changed, in one sentence:** a one-line table cell whose written content is short of its row's `w:trHeight` now has its leading raised to `rowHeightTw - cellBoxTw`, i.e. the cell's `<w:spacing w:before="…" w:line="…" w:lineRule="exact"/>` inside `<w:tc>` grows so the text starts lower inside a row whose declared height did not change.

### 4.2 `accfd2637` — 2026-12-04 14:03 UTC — *"engine: the pitch rung is a table-level decision (+3 clean, 0 regressions)"*

`DocxWriter.java`, inside `table()`, the row loop (+126 lines). Two additions; the second is the one that matters here:

```java
             boolean footRoom = true;
+            // Set when the rung was taken because it lands the row on the PAGE'S OWN pitch.
+            // The cell's own box must then be left exactly as the page measured it: ...
+            boolean rungToPitch = false;
             if (exactRows && rowEdge != null && r + 1 < rowEdge.length) {
                 ...
                     footRoom = (lowest - topPtHere)
                             <= rowHeightTw / (float) TWIPS_PER_PT
                                - FOOT_ROOM_MIN_TW / (float) TWIPS_PER_PT;
+                    if (!footRoom && pitchRungRows > 1 && pitchTwHere > 0
+                            && laidTw(rowHeightTw - ROW_RUNG_UNDER_TW) <= pitchTwHere
+                            && (lowest - topPtHere) <= pitchTwHere / (float) TWIPS_PER_PT) {
+                        footRoom = true;
+                        rungToPitch = true;
+                    }
                 }
             }
             if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;
@@ -7200,7 +7200,7 @@
                 int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
                 if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
-                        && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
+                        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
                     cellBeforeTw = rowHeightTw - cellBoxTw;
                 }
```

**Behaviour changed, in one sentence:** the pitch rung (which declares the row's `<w:trHeight w:val>` 10 tw = 0.5 pt lower) is now taken on many more rows — every row of a table where more than one row qualifies — and on those rows the `338630864` cell fill is switched off, so the table's row declarations drop by one 0.75 pt bucket while the cell keeps its measured `w:before`.

*(At HEAD the `laidTw(…) <= pitchTwHere` test has been refactored into the helper `rungRepairs(rowHeightTw, pitchTw)` by `9bd8886fb` (2026-12-07); the call site, `DocxWriter.java:7178`, is the same condition `accfd2637` introduced.)*

### 4.3 `cc0e28669` — 2026-12-08 — *"engine: a cell fills its row only when the shortfall is Google's, not the page's slack"*

`DocxWriter.java`, `table()` (+ new constant `MAX_FILL_TW = 48` at line 510, and a `cellPlaced` guard):

```java
+                // A CELL PLACED FROM THE PAGE'S OWN BASELINE IS NOT SHORT - IT IS WHERE THE PAGE
+                // DREW IT. ... MEASURED 08 Dec, regression:35_four_typefaces_one_page ...:
+                // blame bisected to engine 338630864 which introduced this block.
+                // THE SHORTFALL THAT IS GOOGLE'S ROUNDING, NOT THE PAGE'S SLACK.
                 int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
                 if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
-                        && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
+                        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw
+                        && deficitTw <= MAX_FILL_TW) {
                     cellBeforeTw = rowHeightTw - cellBoxTw;
                 }
```

**Behaviour changed, in one sentence:** the `338630864` raise now fires only when the shortfall is ≤ 48 tw (2.4 pt) and the cell was not placed from a measured baseline, so most of the cells that were pushed 4–7 px down are left at the page's own baseline. This commit also contains the repo's own blame of `338630864` in its message, and it is the commit that moved `80_gstin…` from 6.45 to 5.41.

### 4.4 `8fb4f5035` — 2026-11-27 02:13 UTC — *"p2w fixer 27nov: table gap spent as w:before (70%), pitch-bound rows declared 10 twips under…"* — **the other half of the window, cleared**

```java
+    private static final int ROW_RUNG_UNDER_TW = 10;
+    private static final float SPACER_SPEND_FRAC = 0.70f;
...
-            int spendTw = Math.min(wantTw, roomTw);
+            int spendTw = Math.round(SPACER_SPEND_FRAC * wantTw);
+            boolean pitchBinds = rowLineTw <= rowTwHere;
+            boolean footRoom = true;
```

**Behaviour changed, in one sentence:** the table gap is spent 70 % into `w:before` instead of clamped to the measured room, and a pitch-bound row is declared 10 tw (0.5 pt) under its own pitch. Both are height changes, so it stays a suspect on paper — but it is cleared by measurement (§5.1).

---

## 5. Ranked conclusion

### 5.1 `10_stamp_as_image` — 0.00 → 5.90

| rank | commit | date | evidence | mechanism |
|--:|:--|:--|:--|:--|
| **1** | **`338630864`** | 2026-11-27 | **the commit that created it: 0.00 → 4.68** | 35 single-line cells get `w:before` raised to the row's height; +2,280 tw total ≈ 6.8 px per cell, so the stamp page's text sits 5–9 px below where the PDF drew it |
| **2** | **`accfd2637`** | 2026-12-04 | **4.68 → 5.90**, the 5.90 the table carries today | the rung becomes takeable where it lands the row on the page pitch → `<w:trHeight w:val>` declared 10 tw lower on those rows and the cell fill suppressed there (`!rungToPitch`); the rows below the rung'd rows move up, the text inside them does not |
| — | `8fb4f5035` | 2026-11-27 | **cleared**: measured 0.00 on that engine | — |
| — | `89263eab0` | 2026-12-04 | **cleared**: A is 4.68 in its own table, and its message reports "5 of 244 documents moved, all five improved" | — |
| — | `560986db8` | 2026-11-27 | re-measure only, no engine file in the diff | — |
| — | `db0f2c128` | 2026-12-04 | re-measure only, publishes the 5.90 | — |

**Mechanism, named in the output XML:** two constructs, in this order.
1. `<w:tc><w:p><w:pPr><w:spacing w:before="N" w:line="M" w:lineRule="exact"/></w:pPr>` — `N` raised from the page's own baseline to `rowHeightTw − cellBoxTw` (`338630864`). Text moves down inside a row that did not move.
2. `<w:trPr><w:trHeight w:val="…" w:hRule="…"/></w:trPr>` — `w:val` reduced by `ROW_RUNG_UNDER_TW = 10` tw on the rows where `rungToPitch` fires, with the cell's `w:before` left at the page value (`accfd2637`). Every row below shifts up by 0.5 pt per rung'd row, so the displacement accumulates down the table.

**One caveat, stated plainly:** git alone bounds the 4.68 → 5.90 step to the pair `{89263eab0, accfd2637}` — the last 4.68 measurement is `89263eab0`'s own table and the next is `db0f2c128`'s, measured on engine `accfd263` (`STATE.json`). Splitting that pair needs a build, which the brief forbids. The split comes from `FINDINGS/eq-dA-01-08DEC-10_STAMP_AS_IMAGE-BISECT.md`, a committed note that reports it built both commits and measured 4.68 on `338630864`, 4.68 on `89263eab0` and 5.90 on `accfd2637`, with the 5.90 row `29.00 / 19.91 / 14.30 / 5.90` matching today's `RANKING.csv` digit for digit. I did not re-run it.

### 5.2 `80_gstin_pan_cin_ifsc_table` — 2.01 → 5.41

| rank | commit | date | evidence | mechanism |
|--:|:--|:--|:--|:--|
| **1** | **`338630864`** | 2026-11-27 | **2.01 → 6.45** at `560986db8`, the first measurement after it; it is in the two-commit window and `8fb4f5035` alone does not explain a 4.4-point rise | 55 single-line cells raised, +2,351 tw total ≈ 4.5 px per cell; text lands 4–5 px below the source baseline inside rows whose `w:trHeight` did not change |
| 2 | `cc0e28669` | 2026-12-08 | **6.45 → 5.41** — a *partial repair*, not a second cause | the raise is now bounded to a 48-tw shortfall and skipped where the cell was placed from a measured baseline, so the cells that no longer fill keep the page's own `w:before`; the residue 5.41 is the cells that still qualify |
| — | `8fb4f5035` | 2026-11-27 | not implicated: the in-repo root-cause census puts this document in the **cell-fill-only** cluster, not the rung cluster | — |

**Mechanism, named in the output XML:** the same `w:spacing w:before` raise inside `<w:tc>` — the GSTIN/PAN/CIN/IFSC table is a grid of one-line cells, which is exactly the shape `338630864` targets, so 55 of its cells moved down 4–5 px each and the table's whole body reads as displaced.

**Cross-check, from a note that measured it independently:** `tools/p2w-bench/FINDINGS/29NOV-REGRESSIONS-ROOT-CAUSED-84-OF-84-TWO-COMMITS-0530-fixer.md` partitioned all 84 share5 regressions between the two 27 Nov engine commits by rebuilding the corpus on `out_patch` (cell fill disabled) and `out_patchB` (`ROW_RUNG_UNDER_TW = 0`). Both of our documents sit in **Cluster A — cell fill only** (`10_stamp_as_image` 0.00 → 4.68, `80_gstin…` 2.01 → 6.45), and disabling the cell-fill block restored **53 of 53** A-only regressions to their exact 15 Nov `document.xml` geometry, with no page-count change on any of 214 documents. That note's falsification of the alternative is what makes `338630864` the single answer for both documents.

---

## 6. Is the baseline number the error instead of the document?

**No — for both rows.** Five pieces of evidence, and one honest gap.

1. **The baseline was re-measured from nothing and reproduced exactly.** `0f55d9220` (2026-11-17): *"The engine was restored to `ead0d0e` at `f6ab687`. The corpus was then measured from nothing — the cache is stamped with the engine commit, so it could not hand back the old engine's numbers — and all 213 documents were measured in four passes… in both 212, exact (<0.005) 212, off (>=0.5) 0."* `f6ab6874c` says the same: it built `ead0d0e` and reproduced `360_restaurant_menu` 34.43, `76_devanagari_table` 7.91, `78_mixed_english_devanagari_line` 13.51 exactly.
2. **The one real baseline error in this history is documented, and it is not these rows.** `ed9fa2b52` (2026-11-18): *"the round baseline was the 16 Nov engine, so the report claimed 42 regressions that did not exist"* — `RANKING-BASELINE.csv` was still the 16 Nov measurement on engine `232f622` while the ranking was the 15 Nov state on `ead0d0e`. It printed "69 of 212 improved (42 regressed)" when the truth was "0 of 212 (0 regressed)". Both of our rows carried the same values on both engines (`0.00` / `2.01` since `326c53103`), so that error never touched them — and it was fixed before the engine work that regressed them began.
3. **The engine behind the 15 Nov row was never stamped — this is the only gap.** `benchmarks/STATE.json` carries `"engine": null` at every commit that could have stamped the 15 Nov row — `1cd2ac341`, `8b0c6f040` (16 Nov), `0f55d9220` (17 Nov), `228d9c1f9` (18 Nov). The first commit+fingerprint pair in the history is `2945cb0+0e592953a0`, recorded at `139599fdf` on 18 Nov; the first stamp on a row we care about is `560986db8` → `33863086+02d20ac38b` (27 Nov) and `db0f2c128` → `accfd263` (04 Dec). So the exact build behind `0.00` is not recorded anywhere. It does not follow that the number is stale: `0.00` is reproduced by an engine eleven days newer (`aa496ebe`, per `FINDINGS/eq-dA-01-…`), and `8fb4f5035` measures 0.00 too — i.e. the 15 Nov value survives the engine moving forward, so it is a real measurement of a real clean state, not a one-off from a lost build.
4. **The source PDF did not change.** The corpus PDFs are not in the repository: `tools/p2w-bench/corpus-fetch.sh` pulls five fixed release assets (`p2w-all-groups`, `p2w-batch-1`, `pdf-to-word-test-corpus-v3`, `p2w-round2-additions`, `corpus-add-31`) from release `corpus-v1` and copies `benchmarks/corpus-extra/` and `benchmarks/realworld/`. `git log` over the whole history therefore cannot show a change to either source PDF, and no commit in the window touches `benchmarks/corpus-manifest.txt`, `corpus-extra/` or `realworld/`. `benchmarks/DOCX-HASHES.json` and `DOCX-CHANGED.json` hash the engine's **output** (both documents are listed under `changed`, 129 of 214), not the input.
5. **The measurement is deterministic, not noise.** `FINDINGS/GATE-MARK-WAS-THE-PREVIOUS-ENGINE-07DEC-fixer.md` records two independent `ConvertAll` runs on the same engine as **byte-identical**, naming `80_gstin_pan_cin_ifsc_table` at 7,047 bytes / 96 gaps both times. A 2.01 → 5.41 swing cannot be a re-render wobble.

**Counter-hypothesis I checked and rejected:** could the `5.90` be a stale table row published by a re-measure? No — `560986db8`'s 4.68 and `db0f2c128`'s 5.90 are each stamped with the engine that produced them, and both are reproduced by building those engines (per the committed bisect note). And `cc0e28669`'s own `regress.py --check` reports the corpus moving as a whole (41 better, 5 worse, no new debt), which is the signature of engine movement, not of a table artefact.

---

## 7. Summary, one line each

* **A `10_stamp_as_image`, 0.00 → 5.90: `338630864` (2026-11-27) created it, `accfd2637` (2026-12-04) deepened it.** The construct is the cell paragraph's `<w:spacing w:before>` being raised to the row's height, and then the row's `<w:trHeight w:val>` being declared 10 tw lower on the rows where the pitch rung fires.
* **B `80_gstin_pan_cin_ifsc_table`, 2.01 → 5.41: `338630864` (2026-11-27) is responsible for the whole rise; today's 5.41 (not 6.45) is because `cc0e28669` (2026-12-08) partially undid it** by bounding the raise to a 48-tw shortfall. Same construct: `<w:spacing w:before>` inside the one-line cells of a grid table.
* **Neither baseline number is the error.** The 15 Nov `0.00` / `2.01` are reproducible, the file has not been re-valued since `326c53103` (15 Nov), the documented baseline error (`ed9fa2b52`, 16 Nov engine) never touched these rows, the source PDFs are pinned release assets that no commit changed, and the pipeline is byte-deterministic. The one genuine gap is that no engine fingerprint was recorded for the 15 Nov row at all.
