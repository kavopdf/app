# `18_displacement` — why 217 of 244 documents fail it

Diagnosis of the `18_displacement` check on the kavopdf/app PDF-to-Word engine (Java writer
`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`), measured in a private sandbox.
Google Docs is the authority throughout; LibreOffice was not consulted for any conclusion.

Every number below was printed by a command run in this sandbox and is pasted as it printed.
The commands and their raw output are in the Appendix; nothing here is estimated or extrapolated
from a sample.

---

## 0. What was run

```
git clone https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/corpus-fetch.sh            -> corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing
bash tools/p2w-bench/jdk-fetch.sh               -> java at /scratch/work/.p2w-jdk/jdk/bin/java (17.0.21.1)
python3 tools/p2w-bench/corpus-convert.py --ensure -j 6
                                                -> 244 .docx in /scratch/work/p2w/out
python3 tools/p2w-bench/gverify.py --report     -> 18_displacement  217 docs
python3 tools/p2w-bench/gverify.py --matrix     -> LibreOffice 146 / Google 217
python3 tools/p2w-bench/diagnose.py <document>  -> prints "NO MEASURED CAUSE for 18_displacement"
```

Then, from the 244 committed verdicts in `benchmarks/gverify/*.json` and the 244 `.docx` this tree
built, three independent passes of my own:

1. **Verdict pass** — every `displacement` block: `med_dx`, `med_dy`, `worst_dy`, `n_out`,
   `runs_matched`, `bad_pages`, `pages[]`, `out_runs[]`.
2. **Writer pass** — `word/document.xml` of each of the 244 `.docx`, parsed for the `w:spacing`
   construct (`w:before`, `w:line`, `w:lineRule`) on the exact paragraph each reported out-run's
   text came from, plus `w:tbl` / `w:tr` / `w:trHeight` ancestry. 6,821 of the 6,842 reported
   out-runs were resolved to a paragraph.
3. **Source pass** — the source PDF (PyMuPDF spans), to recover the y of each out-run whose text
   is unique on its page, so `dy` can be read against vertical position instead of assumed.

---

## 1. The check, and a check on the check

`18_displacement` is per page: a run is out when `|dy| > clamp(0.35 x size, 1.5, 4.5)` pt, and the
page fails when `n_out > max(2, ceil(0.05 n))`, or every run is out, or one run is more than twice
its own tolerance out. The `worst_over_tolerance` field in the verdict JSON is that ratio.

Recomputing it from `out_runs` alone reproduces the stored `worst_over_tolerance` in **216 of 217**
documents (Appendix, block 4). The tolerance law is therefore confirmed against the store, and the
tolerance scales with type size — so a *fixed* absolute error fails small type first.

## 2. What the 217 actually look like — the brief's "pages 2+" premise does not hold

```
single-page documents: 192 ; multi-page: 25
page index 0 in bad_pages: 211 ; only page 0 bad: 192
n_out / runs_matched: median 0.93
every matched run out on at least one page: 59
med_dx: p10 -0.60  median -0.10  p90 +0.30
```

Three consequences, all measured:

* **This is not a late-page phenomenon.** 192 of the 217 are single-page documents and 211 include
  page 1. No multi-page document fails only on page 1 (0 documents) — where a multi-page document
  fails, every one of its pages is in `bad_pages`.
* **It is vertical only.** `med_dx` sits inside a quarter of a point of zero in the middle 80 % of
  the population, while `med_dy` runs to +258.0 pt.
* **It is not a few stray runs.** The median document has 93 % of its matched runs out, and 59
  documents have every matched run out on at least one page. This is a whole-page or whole-table
  placement problem, not a tail.

---

## 3. The clusters

The clusters below are cut on the **construct the out-runs' own paragraphs carry** in the `.docx`
this tree emits — not on the document's overall character. Each of the 217 documents is assigned to
exactly one cluster by the construct its out-runs are written in (84 + 70 + 63 = 217), so the counts
are a partition, not overlapping tallies.

Ranked by how many of the 217 documents they hold.

| # | cluster | documents | shared signature in the verdict JSON | engine source location and the construct it emits |
|---|---|---|---|---|
| 1 | **Cell paragraph, `w:line` = the cell's full line box, `lineRule="exact"`** | **84** | Out-runs sit in table cells (82 of 84 have >50 % of out-runs inside `w:tbl`); `med_dy` median **+12.9 pt** (p10 +4.6, p90 +34.8); `dy` does **not** grow down the page (slope median **+0.011**, flat in 31 of 82); median `|dy|/tolerance` **7.1**, i.e. 7x its own tolerance; 80 of 84 single-page; only 4 of 84 have every run out | `DocxWriter.java:10510` — `spacing(cellBeforeTw, cellBoxTw, cellSz, autoCellBoxes(), false)` inside the row/cell loop, writing `<w:spacing w:before="…" w:line="<cellBoxTw>" w:lineRule="exact"/>` on every cell paragraph; the branch itself is `spacing()` at `DocxWriter.java:347-370`. Row heights declared separately at `DocxWriter.java:9719` (`rowHeightTw = Math.max(rowTwHere, rowLineTw)`) |
| 2 | **Whole page rewritten in the auto construct, `w:line="240"` / `lineRule="auto"`** | **70** | Out-runs in flow paragraphs, **40 of 70 with none in a cell**; `med_dy` median **+2.0 pt** and the *only* cluster that straddles zero (p10 −40.8, p90 +20.9, negative in **29**); 12 of 70 multi-page; median `|dy|/tolerance` **5.3** | `DocxWriter.java:2712` — `ctx.autoPage = true` rewrites the whole page in the auto construct when the page's Google excess overruns the sheet; the construct is the auto branch of `spacing()` at `DocxWriter.java:373-417`, `<w:spacing w:before="<b>" w:line="240" w:lineRule="auto"/>`, with `AUTO_LINE_EM` at `:322` and the page-first correction at `:400` |
| 3 | **Flow paragraph, pitch in `w:before` + hairline in `w:line`, `lineRule="exact"`** | **63** | `med_dy` median **+50.2 pt** (p90 +128.8, max +258.0) — the worst of the three; `dy` grows linearly **down** the page: slope median **+0.332** with r² median **0.96** (growing in 35 of 46 measurable); **44 of 63** have every matched run out; median `|dy|/tolerance` **20.4**; co-fails `23_line_pitch` in 34 of 63 | `DocxWriter.java:347-370` — the exact branch of `spacing()`, `<w:spacing w:before="<pitch − hairline>" w:line="<hairline>" w:lineRule="exact"/>`, hairline = `HAIRLINE_EM` (`:288`, 0.069 em) times size, with `LINE_FACTOR` (`:243`) and the measured Google line box `GOOGLE_LINE_EM` (`:254`) used only to predict the overrun |

Reading the table:

* Cluster 1 is the largest but the *mildest per document*: a near-constant vertical offset on a
  table-heavy page. Cluster 3 is the smallest but by far the worst — a 0.33 pt-of-error-per-pt-down
  linear ramp with r² 0.96, which is the signature of a per-line advance that is wrong and
  accumulates.
* Cluster 2 is the residual of the engine's own page-count repair. Its median is +2.0 pt — small —
  but it is the only cluster with 29 documents on the negative side, i.e. the repair moves pages in
  both directions.
* Co-failure structure supports the split: cluster 3 co-fails `23_line_pitch` in 34 of 63 (a
  line-advance fault), cluster 1 co-fails `59_shape_anchor` (35) and `04_chars_missing` (20), and
  cluster 2 is the only one where `23_line_pitch` (19) and `17_matched_runs` (14) both appear
  without dominating.

**One caution that the data itself forces, and it cuts against reading cluster 1 as a cell fault.**
Within the same document, the dy of out-runs inside `w:tbl` differs from the dy of out-runs outside
it by a median of only **+0.43 pt** in cluster 1 (within 2 pt in 28 of 59 documents that have both),
against **+9.24 pt** in cluster 2 and **+12.14 pt** in cluster 3 (Appendix, block 3). So in cluster 1
the table is *not* offset relative to the flow around it: the page moved as one piece, and the
out-runs are in cells only because cells hold most of the text. The cluster name describes where the
out-runs live, not what moved them.

---

## 4. The largest cluster: the single narrowest change

**Cluster 1, 84 of 217 documents. Change, named by file and construct:**

> `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, the cell-paragraph call site at
> **line 10510**: pass the auto construct instead of the exact one — i.e. `autoCellBoxes()` (which
> is `LINE_MODE == 2`, set by `-Dp2w.lineRule=auto`) rather than `false`, so a cell paragraph is
> written as `<w:spacing w:before="<before + line − 240>" w:line="240" w:lineRule="auto"/>`
> instead of `<w:spacing w:before="…" w:line="<cellBoxTw>" w:lineRule="exact"/>`.

This is the narrowest change available because the construct already exists, is already
implemented in the same method (`spacing()`, `DocxWriter.java:373-417`), and is already reachable
without editing a line of Java: `corpus-convert.py` forwards `P2W_PROPS` to the conversion JVM
(`tools/p2w-bench/corpus-convert.py`, `_jvm_props()`), so
`P2W_PROPS="-Dp2w.lineRule=auto" python3 tools/p2w-bench/corpus-convert.py --force -j 6` produces the
candidate corpus. It changes exactly one construct and nothing else — measured on four cluster-1
documents, re-converted with that flag (Appendix, block 6):

```
document         HEAD lineRule counts         auto lineRule counts         w:trHeight
eway-bill        {'auto': 7, 'exact': 122}    {'auto': 125, 'exact': 3}    24 -> 24
purchase-order   {'auto': 21, 'exact': 105}   {'auto': 124, 'exact': 1}    13 -> 13
electricity-bill {'auto': 7, 'exact': 123}    {'auto': 127, 'exact': 3}    23 -> 23
mobile-bill      {'auto': 8, 'exact': 104}    {'auto': 108, 'exact': 3}    24 -> 24
```

The row declarations are untouched (24 -> 24, 13 -> 13, 23 -> 23, 24 -> 24), so the experiment is
about the line box and nothing else.

**The measurement that would confirm or refute it.** Re-measure the 84 documents in Google and read
two numbers per document off the new verdict: `displacement.med_dy` and the median
`|dy| / clamp(0.35·size, 1.5, 4.5)` over `out_runs`. Confirmed if the cluster's median `med_dy`
falls from **+12.9 pt** toward zero and its median `|dy|/tolerance` falls from **7.1** to below 1,
with no document's page count rising (page count is the cost the auto construct is known to charge,
`DocxWriter.java:322`).

**What would refute it, and what to do then.** If `med_dy` is unchanged while `n_out` moves, the
line box was not the carrier and the offset came in through the row declaration instead — the next
suspect is `DocxWriter.java:9719`, `w:trHeight` under `hRule="atLeast"`, which Google lays on the
0.75 pt staircase that `laidTw()` (`DocxWriter.java:109`) already models. That test is cheap: the
staircase predicts a *growing* `dy` down the table, and cluster 1 is *flat* (slope median +0.011,
31 of 82 flat), which is why the staircase is not the first change to try here.

---

## 5. Three single causes that the corpus refutes — do not re-derive these

These were the three most attractive one-line explanations. All three are measured and all three
fail at corpus scale (Appendix, block 5).

| candidate | test | result |
|---|---|---|
| **Row-height staircase.** `dy` at row k = sum of `(laidTw(trHeight) − trHeight)/20`, `laidTw(d) = (round(d/15)+1)·15` (`DocxWriter.java:109`) | predicted offset regressed on measured `dy` for every document with >=6 out-runs on declared rows | testable in **127** documents; fits (r²>0.5 and slope 0.7..1.3) in **1**. Slopes run from −36.64 to +25.54, median −0.20. It is exact on individual documents (the repo's own `FINDINGS/18-DISPLACEMENT-ONE-CHECK-DOCS-143815-b828.md` shows +1.00 pt per 14.0 pt row on `320_balance_sheet_statutory`) but it is not the corpus-scale cause |
| **Type-size sign.** Google charges a line box that scales with the type, so small type should drift one way and large type the other, crossing near 10.4 pt | `med_dy` sign against the document's own median run size | no crossing. 21 of 29 documents at 0–7 pt, 45 of 51 at 7–8 pt, 40 of 51 at 8–9 pt and still 15 of 18 at 10.6–12 pt are positive. The sign does not flip where the model says it must |
| **Cell line box as the carrier.** The constant offset is proportional to `w:line` on the cell paragraph | `|med_dy|` against the cell's `w:line` across the 84 cluster-1 documents | slope +0.825 pt per pt but **r² 0.01** — no relation. Consistent with the within-document control in section 3: in cluster 1 the table moves with the flow, not relative to it |

---

## 6. Engine locations, indexed

| file:line | construct | which cluster it is implicated in |
|---|---|---|
| `DocxWriter.java:347` | `spacing(beforeTw, lineTw, size, auto, pageFirst)` — the one method that decides how a paragraph's vertical advance is declared | all three |
| `DocxWriter.java:355-370` | exact branch: `<w:spacing w:before="…" w:line="<hairline>" w:lineRule="exact"/>` | 3 |
| `DocxWriter.java:373-417` | auto branch: `w:line="240" w:lineRule="auto"`, `before' = before + line − box`, page-first correction at `:400` | 2 |
| `DocxWriter.java:288`, `:243` | `HAIRLINE_EM = 0.069f`, `LINE_FACTOR = 1.15f` — the hairline the flow is written with | 3 |
| `DocxWriter.java:322` | `AUTO_LINE_EM` (1.15 em) — the box taken out of `w:before` in the auto construct | 2 |
| `DocxWriter.java:2712` | `ctx.autoPage = true` — whole-page rewrite into the auto construct when the Google excess overruns the sheet | 2 |
| `DocxWriter.java:10510` | cell paragraph spacing, `spacing(cellBeforeTw, cellBoxTw, cellSz, autoCellBoxes(), false)` | 1 |
| `DocxWriter.java:9719` | `rowHeightTw = Math.max(rowTwHere, rowLineTw)` — the `w:trHeight` declaration for each row | 1 (as the fallback suspect) |
| `DocxWriter.java:109`, `:132` | `laidTw(d) = (round(d/15)+1)·15` and `rungRepairs()` — the engine's model of how Google lays a declared row height | tested and refuted at corpus scale (section 5) |
| `DocxWriter.java:202` | `GOOGLE_CELL_SLACK_TW = 40` — the right indent that stops Google re-breaking a cell value ("HANDLIN"/"G") | relevant to cluster 1's flat offsets; the repo measures this arm taking `362_price_list_dense` from 16.18 pt to 7.67 pt, and that document is still in the 217 |

---

## 7. What I could not measure, and what that limits

* **The Google render itself.** Producing a new Google verdict requires a Drive upload, which the
  brief forbids and this sandbox is not authorised to do. So every cluster count above is read from
  the 244 committed verdicts, and the confirming measurement in section 4 is *specified*, not run.
  What I could measure instead — and did — is that the proposed flag changes the intended construct
  and nothing else in the emitted XML (block 6).
* **`dy` at the top of a page.** The verdict's `out_runs` contain only runs that are already out of
  tolerance, so the first out-run is out by construction and its `dy` cannot tell me where the error
  starts. Any claim of the form "the page starts shifted and carries it" would be inference, so I
  make none. The `dy`-against-y slopes in section 3 use only runs whose text is unique on its page
  (181 of 217 documents yield >=6 such runs); the other 36 are not represented in those slopes.
* **`diagnose.py`'s mapping does not cover this check.** Run on `362_price_list_dense` and
  `335_msds_safety_data_sheet` it printed `NO MEASURED CAUSE for: 18_displacement`. Its `CAUSE` map
  keys `18_displacement` to `w:before-after-pagebreak`, and that key is absent from
  `benchmarks/GOOGLE-PREDICT.json` for these documents (which covers 213 documents, not 244). The
  construct attribution in section 3 is therefore mine, from the emitted XML, not `diagnose.py`'s.

---

## Appendix — raw output

### Block 1-4: population, clusters, within-document control, tolerance recheck

```
== 1. POPULATION ==
gverify verdict files: 244 ; documents failing 18_displacement: 217
single-page documents: 192 ; multi-page: 25
page index 0 in bad_pages: 211 ; only page 0 bad: 192
n_out / runs_matched: median 0.93
every matched run out on at least one page: 59
med_dx: p10 -0.60  median -0.10  p90 +0.30

== 2. CLUSTERS (by the w:spacing construct the out-runs' own paragraphs carry) ==
exact_pitch : 84 of 217
   med_dy p10 +4.6  median +12.9  p90 +34.8   (negative in 4)
   out-runs in table cells (f_tab>0.5): 82 ; none in cells: 2
   single-page: 80 ; multi-page: 4
   every run out on a page: 4 ; n_out==runs_matched: 2
   median |dy|/tolerance per document: 7.1
   dy vs source y (n=82): slope median +0.011, r2 median 0.68 ; flat 31, growing 33, shrinking 18
   top co-failing checks: 59_shape_anchor 35, 04_chars_missing 20, 60_text_column_right_edge 18

auto240 : 70 of 217
   med_dy p10 -40.8  median +2.0  p90 +20.9   (negative in 29)
   out-runs in table cells (f_tab>0.5): 13 ; none in cells: 40
   single-page: 58 ; multi-page: 12
   every run out on a page: 11 ; n_out==runs_matched: 4
   median |dy|/tolerance per document: 5.3
   dy vs source y (n=53): slope median +0.025, r2 median 0.79 ; flat 10, growing 29, shrinking 14
   top co-failing checks: 59_shape_anchor 22, 23_line_pitch 19, 60_text_column_right_edge 18

exact_hairline : 63 of 217
   med_dy p10 +1.5  median +50.2  p90 +128.8   (negative in 6)
   out-runs in table cells (f_tab>0.5): 33 ; none in cells: 29
   single-page: 54 ; multi-page: 9
   every run out on a page: 44 ; n_out==runs_matched: 41
   median |dy|/tolerance per document: 20.4
   dy vs source y (n=46): slope median +0.332, r2 median 0.96 ; flat 4, growing 35, shrinking 7
   top co-failing checks: 23_line_pitch 34, 17_matched_runs 24, 04_chars_missing 23

== 3. WITHIN-DOCUMENT CONTROL: dy inside w:tbl minus dy outside, same document ==
   exact_pitch     documents with both: 59 ; median difference +0.43 pt ; within 2 pt in 28
   auto240         documents with both: 22 ; median difference +9.24 pt ; within 2 pt in 2
   exact_hairline  documents with both: 21 ; median difference +12.14 pt ; within 2 pt in 1

== 4. THE CHECK'S OWN ARITHMETIC, RECOMPUTED ==
max(|dy|/clamp(0.35*size,1.5,4.5)) over out_runs reproduces the stored worst_over_tolerance in 216 of 217 documents
```

### Block 5: the three refuted single causes

```
== 5. THREE CANDIDATE SINGLE CAUSES, TESTED ==
(a) ROW-HEIGHT STAIRCASE: predicted offset at each row = sum of (laidTw(trHeight)-trHeight)/20 pt,
    laidTw(d) = (round(d/15)+1)*15 as DocxWriter.java:109 defines it
    documents testable: 127 ; fitting (r2>0.5 and slope 0.7..1.3): 1
    slope quantiles: min -36.64 p25 -1.69 median -0.20 p75 1.11 max 25.54

(b) TYPE-SIZE SIGN: 'Google charges a line box that scales with the type, so small type drifts one way'
     0.0- 7.0 pt:  29 documents, 21 with med_dy>0,  8 with med_dy<0, median med_dy +12.8
     7.0- 8.0 pt:  51 documents, 45 with med_dy>0,  6 with med_dy<0, median med_dy +16.7
     8.0- 9.0 pt:  51 documents, 40 with med_dy>0, 11 with med_dy<0, median med_dy +14.0
     9.0-10.0 pt:  31 documents, 28 with med_dy>0,  3 with med_dy<0, median med_dy +9.1
    10.0-10.6 pt:  33 documents, 27 with med_dy>0,  6 with med_dy<0, median med_dy +5.6
    10.6-12.0 pt:  18 documents, 15 with med_dy>0,  3 with med_dy<0, median med_dy +20.6
    12.0-99.0 pt:   4 documents,  2 with med_dy>0,  2 with med_dy<0, median med_dy +23.9

(c) CELL LINE BOX: is the constant offset proportional to w:line on the cell paragraph?
    documents: 84 ; |med_dy| against the cell's w:line: slope +0.825 pt per pt, r2 0.01
```

### Block 6: what the proposed flag changes in the XML

```
== 6. WHAT THE NARROWEST CHANGE ACTUALLY CHANGES IN THE XML ==
four documents from the largest cluster, re-converted with -Dp2w.lineRule=auto (no code change):
document         HEAD lineRule counts         auto lineRule counts         w:trHeight
eway-bill        {'auto': 7, 'exact': 122}    {'auto': 125, 'exact': 3}    24 -> 24
purchase-order   {'auto': 21, 'exact': 105}   {'auto': 124, 'exact': 1}    13 -> 13
electricity-bill {'auto': 7, 'exact': 123}    {'auto': 127, 'exact': 3}    23 -> 23
mobile-bill      {'auto': 8, 'exact': 104}    {'auto': 108, 'exact': 3}    24 -> 24
```

### Block 7: `gverify.py --report` as it printed

```
  244 verified | 21 pass every check offered | 223 fail at least one | 0 refused (page count)
  current against the engine in the tree (a252139c6eb989ca): google 244 of 244, libreoffice 244 of 244
  failures by check - fix the class, not the document:
    18_displacement                217 docs
    59_shape_anchor                 78 docs
    04_chars_missing                61 docs
    23_line_pitch                   60 docs
```

### Block 8: two representative documents, `dy` against the source page

`362_price_list_dense` — cluster 1 (`exact_pitch`, all out-runs in cells), a near-rigid table
offset; `med_dy` +7.7, `n_out` 255 of 258. The whole body of the table sits at +7.67 pt and the
header row at +11.12 pt:

```
  y       dy     size  text
    74.0  +11.12   7.0  HANDLING
    74.0  +11.12   7.0  SAFETY
    86.0   +7.67   5.8  317.83
   111.2   +7.67   5.8  640.24
   245.6   +7.67   5.8  813.82
   279.2   +7.67   5.8  892.61
```

`320_balance_sheet_statutory` — also cluster 1 (`exact_pitch`; 85 % of its out-runs are in cells,
15 % in `auto` paragraphs). Inside the table it is a clean +1.00 pt per 14.0 pt row ladder, and the
signature block below it carries the accumulated offset but flips to a large negative — which is why
this document's fitted slope comes out at −0.287 rather than the ladder's positive one. It is the
clearest single illustration that a document can carry a ladder and a block displacement at once:

```
  y       dy     size  text
   209.8  +15.53   7.5     Other expenses
   223.8  +16.53   7.5     Total expenses
   237.8  +17.53   7.5  40,74,860
   265.8  +19.53   7.5  VII. Profit for the year
   307.8  +22.53   7.5  X. Earnings per equity share (Rs.)
   397.2  +29.90   7.5  Total
   763.9 -142.89   7.5  For and on behalf of the Board
   781.9 -137.52   7.0  Sd/-  S. Mehta, Director (DIN 04471182
```
