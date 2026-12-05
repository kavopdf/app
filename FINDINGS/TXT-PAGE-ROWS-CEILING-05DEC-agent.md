# Row scope: does a PAGE-level assembler recover the residual rows, and is it safe?

Measured on the full 244-document corpus, engine built from `HEAD` (f563bd6b), `.txt` leg only.
Every number below is a measurement, not an estimate. Files: `TxtWriter-page-rows.patch` (the
patch, applies cleanly to `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java` at HEAD).

---

## 0. How this was measured (so it can be re-run)

* **Engine.** The repo is Android; the engine compiles as plain Java against
  `com.tom-roush:pdfbox-android:2.0.27.0` (AAR from Maven Central, `classes.jar` + `assets/`)
  plus the `tools/engine-verify/stubs` shims, with `PdfSigner.java` excluded (needs BouncyCastle,
  not on the `.txt` path). Compiled with `ecj` on a JRE; driven by `tools/engine-verify/ConvertAll`.
* **Corpus.** All 244 documents: the four `corpus-v1` release zips (211) + `benchmarks/corpus-extra`
  (34) + `benchmarks/realworld` (2), names matching `benchmarks/corpus-manifest.txt` exactly.
* **Row instrument.** `tools/p2w-bench/txt-rows.py` (the brief's own definition: a row = the words
  sharing a baseline, `round(y0/3)`; intact = that string appears contiguously inside one `.txt` line).
* **Check battery.** `tools/p2w-bench/verify_txt.py` `compare()` — all 12 `.txt` checks, all 244.
* **Provenance.** An instrumented copy of `TxtWriter` (byte-identical `.txt` on all 244 — verified
  with `cmp`) records for every emitted line: page, block index, para identity, column band, the
  model line it came from, x/y/size, its leading-space column `pad` and the row's end column `end`.
  That is what attributes a split row to a cause without guessing.
* **`.docx`.** Content-hash over every zip entry, before vs after: **0 of 244 differ**. `TxtWriter`
  is not on the `.docx` path.

## 1. Baseline reproduces the brief

| | rows | intact | split | integrity |
|:--|--:|--:|--:|--:|
| HEAD, all 244 | 9,528 | **8,318** | 1,210 | **87.30 %** |

The brief says 8,320 / 87.3 %. The 2-row difference is in the 0.02 % noise of a corpus that was
re-fetched from the release zips; the 9,528 denominator and the 87.3 % reproduce exactly.

## 2. Every one of the 1,210 residual rows, attributed

Population = the 1,210 split rows exactly as `txt-rows.py` counts them. Cells are cut with the
t14 gutter rule; each cell is located in the `.txt` by provenance, not by string matching alone
(non-ASCII is matched as a wildcard, so a ligature the `.txt` could not decode is not mistaken
for a lost word).

| cause | rows | share |
|:--|--:|--:|
| `CROSS-PARA, CROSS-BAND` — the named cause; the row's cells sit in two `page.columns` bands | 341 | 28.2 % |
| `CELL NOT IN THE .txt` — a cell of the row is absent from the file entirely (text loss, t01's finding) | 149 | 12.3 % |
| `SINGLE-CELL, text mangled` — **not a split at all**: the row is on one line, a ligature glyph arrived as U+FFFD | 148 | 12.2 % |
| `SAME PARA, COLUMN GUARD` — one Para, but `pad <= rowEnd`, so the writer starts a new line | 139 | 11.5 % |
| `CROSS-PARA, SAME BAND` — two Paras inside one band | 106 | 8.8 % |
| `SAME PARA, OTHER` — one Para, guard passes, still on two lines (multi-line cell, duplicate-draw guard) | 80 | 6.6 % |
| `TABLE ROW SPLIT` — the row is written by `appendTable`, split across output lines | 75 | 6.2 % |
| `TABLE-PARA` — one cell in a Table block, another in a Para | 59 | 4.9 % |
| `SINGLE-CELL, split inside the cell` — one cell whose text is broken across lines | 57 | 4.7 % |
| `SINGLE-CELL, text lost` | 39 | 3.2 % |
| `SAME PARA, BASELINE TOLERANCE` — `|dy| > 0.5 * size`, so not one row to the writer | 10 | 0.8 % |
| `PIECE SPLIT` — `pageOrderByColumn` cut one Para at a gutter and wrote the halves apart | 7 | 0.6 % |
| **total** | **1,210** | |

Three consequences, all measured:

1. **Only 454 rows (37.5 %) are cross-Para at all** — 341 + 106 + 7. That is the entire population
   a page-level scope can even see. The brief's "~1,000–1,200 rows" are not all one defect.
2. **336 rows (27.8 %) are not row-assembly defects**: 148 are already on one line (a glyph problem),
   188 have text that is not in the `.txt` at all (t01's finding).
3. The next-largest real cause after the bands is **the column guard inside one Para** (139) — which
   a change of *scope* cannot touch, because those cells are already in the same Para.

## 3. The experiment: assemble rows across the whole page

Implemented in `TxtWriter` (`.txt` only, nothing writes back to the model): every line of every
plain `Para` on the page is collected with its x, y, size and text, grouped into baselines, and a
group spanning more than one Para is moved into the Para that owns its leftmost fragment. Nothing
else changes — each line keeps its own x, y and size, so `appendPara`'s existing row rule decides
exactly what it decided before. The only new thing is **scope**.

Three rules had to be added because the first version of the merge was wrong in ways the corpus
caught immediately, and they are part of the result, not decoration:

* **anchor after the last own cell left of it** (a paragraph can hold several cells of one row; the
  adopted cell has to land after the last of them, or the row is cut in the middle);
* **never strand one cell** (if a paragraph holds two cells of the baseline and only one is taken,
  the other is left alone on a line — `350_question_paper`'s "1a." beside its "[08]");
* **only a fragment that actually moves leaves its paragraph** (marking a merely-considered
  candidate as moved deleted the text of every row the strand rule then declined — 32 tokens on
  two account forms, caught by the token-multiset check).

### 3.1 Direction one: what it recovers

| build | intact | split | integrity | docs worse |
|:--|--:|--:|--:|--:|
| HEAD | 8,318 | 1,210 | 87.30 % | — |
| page-level, **ungated** (`-Dp2w.pageRows=all`) | **8,397** | 1,131 | **88.13 %** | 1 doc, −1 row |
| page-level, **grid gate** (the patch) | **8,362** | 1,166 | **87.76 %** | **0** |

Words lost / gained, token multiset over all 244: **0 / 0** in both builds. Newly failing checks
across the 12-check battery: **0** in both; the ungated build also turns `legal-pleading-us-02`
`t08_line_order` from FAIL to PASS.

Recovered per document (grid gate): `bank-statement-horizontal-rules-only` +19,
`gst-invoice-horizontal-rules-only` +7, `legal-pleading-us-01` +6, `Prakashan_Print_Fidelity_Handbook`
+3, `041122-Account_Opening_Form` +2, `legal-indian-court-03` +2, `legal-pleading-us-02` +2,
`Account_Opening_Form_Fillable_filled` +1, `checkbox-ticked-06` +1, `mutual-fund-statement` +1.

What it looks like (bank statement, HEAD above, patch below):

```
            Date       Value date  Narration                                    Cheque no.
                                                                                  Withdrawal     Deposit        Balance
            01-09-2026  01-09-2026 UPI/DR/556677889900/INDIAFILINGS/GOVT               4411
                                                                                  6,08,523.96              22,67,876.24
```
```
            Date       Value date  Narration                                    Cheque no.  Withdrawal     Deposit        Balance
            01-09-2026  01-09-2026 UPI/DR/556677889900/INDIAFILINGS/GOVT               4411     6,08,523.96              22,67,876.24
```

### 3.2 Direction two: what it damages

**On this corpus it welds no two-column document, and that is a fact about the column guard, not
about the merge.**

* 30 documents are two-column (or three-column) by name and geometry (`2col`, `3col`, `two_col`,
  `journal`, `newspaper`, `newsletter`, `magazine`, `brochure`, `column`). **None of their 30 `.txt`
  files changes by one byte** in either build.
* The merge does fire on `newsletter-3col-header-footer`: 18 cross-column adoptions on page 0, e.g.
  `"The quarter closed with revenue of 412 crore"` (x=42.5) adopted into the paragraph that owns
  `"We exited two low-margin contracts in the"` (x=392.1). **0 of those 18 end on one line.** The
  writer refuses them: the first column's line is 44 characters from column 8, so its row end is
  column 52, and the middle column starts at column 43 — the guard fires before the third column is
  even reached. The weld the brief predicts is prevented by the ruler, not by a rule.
* The one document the ungated build makes worse is **`382_architecture_diagram`**, −1 row, and it
  is not a two-column page: a diagram label `batch` is pulled from its own line into the row above.
  ```
  HEAD                        TMS                          raw                    models
                                         batch
  page-level (ungated)        TMS            batch         raw                    models
  ```
  That single row is why the ungated variant does not meet the brief's "no document worse" bar.

**So the honest reading of direction two is: the predicted damage did not occur here, and the
reason it did not occur is not a safeguard anyone designed.** In a two-column page whose left line
is short enough, `pad(right) > rowEnd(left)` holds and the merge would weld the two columns. That is
exactly why the shipped rule is gated on grid evidence rather than left ungated.

## 4. The safe rule, and why this one

The gate the brief suggests — "is the gap between the bands a real gutter" — was tried first and
**does not work as a gate**, and this is measurable:

* The **model's own gutter rule** (`pageOrderByColumn`, the one the `.docx` writer uses) fires on
  only 7 rows in the whole corpus, and it never fires on the newsletter, so gating on "the page has
  no Piece" changes the result by **0 rows** (8,394 in both runs). It is free, and it protects
  nothing.
* A **projection gutter detector** (an empty vertical band ≥15 pt wide with text on both sides) fires
  on 65 of the 244 documents — and it fires on tables, because a table's column gap is the same shape
  as a gutter. It would block 19 of the 29 rows the gate has to keep (`bank-statement`'s amount
  column is one of its "gutters").

What does separate a gutter from a table column is **how many boundaries a baseline carries**. Two
columns of body text put ONE boundary on the baseline they share. A row of a table puts a boundary
between every pair of its cells. That is the test `txt-rows.py` (t14) already uses to decide a
baseline is a row at all, and the same idea as `pageOrderByColumn`'s "a grid is not two columns".
The patch implements it from `Para.boxes` (the page's own x/right per drawn line — not the writer's
ruler), and adds the fill guard t14 uses so a column of body text that fills its measure is not
mistaken for a row of cells:

**A row may be assembled across Para boundaries only if**
1. it has at least **two** cell boundaries of its own, and at least one of them is **columnar** —
   the same x, within 2.5 pt, is a cell boundary on **3 or more** baselines of the page; and
2. the **median cell fills less than 0.80 of its slot** (a column of body text fills its measure;
   a table's cells do not); and
3. the paragraph being drawn from is not **stranded** — if it holds two cells of that baseline,
   both move or neither does; and
4. the page was not already cut at a gutter by `pageOrderByColumn` (no Piece on the page).

Rule 2 is what rejects `newsletter-3col-header-footer` (18 adoptions → 0); rule 1 is what rejects
the two-column pages whose bands carry a single boundary; rule 3 is what keeps
`350_question_paper` intact; rule 4 is free but principled.

## 5. Proof of the patch

Built from `HEAD` + `TxtWriter-page-rows.patch` only, 244 documents converted, `.txt` only.

| requirement | result |
|:--|:--|
| row integrity, all 244 | **8,362 / 9,528 = 87.76 %** (HEAD 8,318 = 87.30 %), **+44 rows** |
| no document worse | **0 documents lose a row** (10 documents gain, 4 change with no net row change, 230 files byte-identical) |
| no word lost or gained | token multiset per document, all 244: **lost 0, gained 0** |
| no two-column document welded | 30 two-column documents: **0 `.txt` files changed**; `newsletter-3col-header-footer` adoptions 18 → **0** |
| the 8,320 rows already intact | 230 of 244 `.txt` files are byte-identical to HEAD; in the 14 that change, no row that was intact becomes split (0 documents worse, measured per document) |
| nothing else regresses | 12-check battery: **0 newly failing**, 0 newly passing, 38 failing (same as HEAD) |
| `.docx` untouched | content hash over every zip entry: **0 of 244 differ** |
| line counts | 14 documents lose lines (merged rows), as intended; `t04_structure` (demoted) does not newly fail anywhere |

## 6. The ceiling — and why the answer is "no" to the brief's premise

The brief asks whether page-level scope recovers ~1,000–1,200 rows. **It recovers 44 safely, 80 at
most.** The reason is arithmetic, and it is the single most useful number in this report:

* 454 of the 1,210 residual rows are cross-Para (37.5 %).
* Of the 446 cross-band rows, **241 are impossible to join even with the scope removed**: the row's
  cells rendered on the writer's own ruler already overrun each other — `pad(next) <= end(prev)` —
  so `appendPara` must start a new line or weld two words. 205 are arithmetically joinable; the
  ungated build actually recovers 152 of those, and the rest are lost to three-or-more-cell rows
  where the last cell overruns.
* The writer's ruler is 0.6 em of the document's median size. A row set in a smaller face than the
  document's median (a 7 pt amount column in a 9 pt document, a form's 8 pt labels) is measured
  wider in characters than the page drew it, so a long label's rendered length passes the next
  cell's page column. That is the same ruler that `t13_amount_columns` and `t02_position` are
  scored against, and changing it is a different, larger piece of work.

So: **the residual is not mainly a scope defect.** It is 139 guard-blocked rows inside one Para,
241 ruler-blocked cross-band rows, 188 rows whose text is not in the file at all, and 148 rows that
are already on one line. A page-level assembler is worth +44 rows (0.46 pp) and no more, and it is
worth taking because it is free, but it will not close the gap the brief hopes to close. The next
move with real headroom is the column ruler, not the assembler's scope.

## 7. What would falsify this

* Any of the 244 `.txt` files differing on a re-run of the patched engine (the patch is
  deterministic; the corpus was converted twice here and compared).
* Any document losing a row on a re-score with `txt-rows.py`; any token multiset differing; any
  newly failing check in `verify_txt.compare`.
* A two-column document whose `.txt` changes — the gate should make that impossible, and the
  newsletter is the case that proves it (18 adoptions → 0).

## 8. Open questions

1. **`-Dp2w.pageRows` defaults to `grid1` in the patch.** If the project prefers a flag defaulted
   off for a measurement cycle, flip the default in one line (`PAGE_ROWS_MODE`); `off` reproduces
   HEAD byte for byte and `all` gives the ungated upper bound.
2. **`382_architecture_diagram` (ungated only, −1 row) is not fixed.** It is the reason the ungated
   variant is not shippable under the "no document worse" bar; the grid gate rejects that page, so
   the shipped patch does not touch it.
3. **The ruler.** 241 cross-band rows and 139 same-Para rows are blocked by the 0.6 em column
   arithmetic, not by scope. Whether the ruler may be made per-line (it is scored by `t02_position`
   and `t13_amount_columns`) is a decision this measurement cannot make.
