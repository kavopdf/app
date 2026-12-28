# Is there an ENGINE-visible quantity that separates the 4 pBdr GAINS from the 5 pBdr LOSSES (28 Dec, attempt 47, 88 moved documents)?

**Answer: no.** Over 50 engine-visible quantities measured on the engine's own model and on the
`.docx` it emits, **no single threshold and no pair of thresholds separates the 4 gains from the 5
losses**. The only quantity in the whole battery that does separate them is Google's own
`med_dy` (107.4 / 114.7 / 190.8 / 113.2 pt for the gains against 9.1 / 9.6 / 21.4 / 16.7 / 15.5 pt
for the losses) — which is a property of Google's render, not something the engine can compute.
One three-term conjunction of engine-visible quantities does separate them, and it is worthless:
it selects 46 of the 82 affected documents.

Nothing in the repository was modified, committed or pushed. All probes were compiled into
`/scratch/work/engine-probe` and `/scratch/work/CS/tools/engine-verify/out`.

---

## 1. What was measured, and how

* Engine built from HEAD `d18f7d0f42813e8d` (`tools/p2w-bench/build-engine.sh`), corpus fetched
  (244 PDFs), converted 244/244 (`corpus-convert.py --ensure`, 2.0 min) → the HEAD `.docx`.
* **`TableProbe.java`** (compiled against the built engine classes, run over the affected
  documents) dumps `PdfToWord.Table`'s own fields per table: `rows`, `cols`, `top/bottom/left/right`,
  `ruled/innerH/innerV/recut`, the six `sideDrawn[]` flags, `sideStroke[4]`, `rowEdge[]`, and per
  interior edge whether `rowStroke[k]` is drawn. Plus per row: the page's own pitch
  `rowEdge[r+1]-rowEdge[r]` and the slack `rowEdge[r+1] - cellY[r]`.
* **`SqzProbe.java`** (a private copy of `DocxWriter.java` under `/scratch/work/engine-probe` with
  one `System.err.println` added at each of the two `ctx.squeeze` assignments; the repo's source is
  untouched) dumps the `fitPage` squeeze factor per page. It reproduces the HEAD `.docx` byte for
  byte (md5 `c4ad5352f59b70634ffd2550172668b6` on `402_calendar_month_grid`).
* **Affected set.** A document is affected iff its HEAD `word/document.xml` carries a table whose
  `w:insideH` is `single` with ≥ 2 rows — `borders()` writes `single` exactly when `sideDrawn[4]`
  is true, which is the arm's own condition. That gives **82 documents**, of which the 9 named
  documents are 4 gains and 5 losses and **73 are unlabelled**. (The 28 Dec run reported 88 moved
  `word/document.xml`; 6 of its 88 are not reconstructible from HEAD output — I did not rebuild the
  arm. Selectivity below is stated against the 73 unlabelled documents; against the run's 79 the
  counts can be at most 6 higher.)

---

## 2. The measured table — the 9 named documents

All 9 are structurally identical on every "shape" question the brief names: all 9 are ruled tables
(`t.ruled = true`), none has `innerH`, all 9 have `sideDrawn[4] = 1`, **all 9 have a drawn
`rowStroke[k]` on 100 % of interior row edges**, all 9 have the page's own `rowEdge[]` (100 % of
tables), and all 9 have `squeeze = 1.0` on every page.

| document | | tables w/ insideH drawn | Σ(rows−1) | table extent (pt) | row pitch min–max (pt) | median slack `rowEdge[r+1]−cellY` (pt) | frac rows slack < 2 pt | extent ÷ page H | rowStroke drawn on interior edges | rowEdge known | fitPage squeeze | arm's max Δ = 0.5·Σ(rows−1) (pt) | Google `med_dy` (pt) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `324_loan_amortisation_schedule` | **GAIN** | 6 | 240 | 3198.0 | 13.0–13.0 | 4.10 | 0.000 | 3.80 | 1.00 | 1.00 | 1.000 | **120.0** | 107.4 |
| `76_devanagari_table` | **GAIN** | 1 | 5 | 104.0 | 15.0–29.0 | 4.90 | 0.200 | 0.12 | 1.00 | 1.00 | 1.000 | 2.5 | 114.7 |
| `script-devanagari-heavy-08` | **GAIN** | 1 | 6 | 203.0 | 29.0–29.0 | 15.20 | 0.000 | 0.24 | 1.00 | 1.00 | 1.000 | 3.0 | 190.8 |
| `script-gujarati-04` | **GAIN** | 1 | 4 | 131.0 | 26.0–27.0 | 12.80 | 0.000 | 0.16 | 1.00 | 1.00 | 1.000 | 2.0 | 113.2 |
| `402_calendar_month_grid` | LOSS | 1 | 5 | 372.0 | 62.0–62.0 | 48.00 | 0.000 | 0.44 | 1.00 | 1.00 | 1.000 | 2.5 | 9.1 |
| `purchase-order` | LOSS | 1 | 12 | 220.0 | 6.0–19.0 | 8.28 | 0.083 | 0.26 | 1.00 | 1.00 | 1.000 | 6.0 | 9.6 |
| `40_devanagari_shaping_font` | LOSS | 1 | 6 | 104.0 | 14.0–15.0 | 4.80 | 0.833 | 0.12 | 1.00 | 1.00 | 1.000 | 3.0 | 21.4 |
| `boq-tender-bill-of-quantities` | LOSS | 1 | 25 | 478.0 | 18.0–19.0 | 8.11 | 0.000 | 0.57 | 1.00 | 1.00 | 1.000 | 12.5 | 16.7 |
| `table-with-merged-cells` | LOSS | 1 | 11 | 220.0 | 18.0–19.0 | 7.68 | 0.455 | 0.26 | 1.00 | 1.00 | 1.000 | 5.5 | 15.5 |

(Also computed per document and equal across all 82: `w:trHeight` per affected row, its min /
median / max / mean / distinct count / coefficient of variation, paragraphs per cell, merged cells,
anchored shapes inside cells, `w:tblW`, page width/height, `n_tables` in the document.)

**The single most telling column is the second from the right.** The arm adds
`w:pBdr/w:bottom sz=4` (0.5 pt) to the last paragraph of every cell of every affected row, and it
*kapped `insideH` drawn*, so the most height it can add to a document is 0.5 pt × Σ(rows−1):
120.0 pt for `324`, and **2.0–3.0 pt for the other three gains**. Their measured displacement is
107.4–190.8 pt. Three of the four gains were cleared of `18_displacement` by a construct that can
move their text by at most 3 pt — the gain cannot be the row-height term, so no quantity that
predicts a row-height effect can predict the gain.

---

## 3. The candidate predicates, and why each fails

50 quantities were screened (both directions, every distinct value as a threshold = **2 806
predicates**):

```
delta_050, delta_075, dx_delta_pred, dx_frac_slack_le05, dx_frac_slack_lt2, dx_max_rows,
dx_multi_para_rows, dx_n_aff, dx_n_rows_aff, dx_n_tables, dx_pageH, dx_pageW, dx_slack_max,
dx_slack_med, dx_slack_min, dx_sum_rows_minus1, dx_sum_trh, dx_trh_cv, dx_trh_distinct,
dx_trh_max, dx_trh_mean, dx_trh_med, dx_trh_min, dx_trh_sum_over_pageH, extent,
extent_over_pageH, interior_edges, max_rows, med_dy, min_squeeze, n_aff, n_out, n_tables,
nrows_span, pageH, pitch_max, pitch_min, rowEdge_known, rowEdge_known_frac,
rowStroke_drawn_frac, rowStroke_lt12_frac, rowSum, rowSum_over_pageH, slackLt1_frac,
slackLt2_frac, slack_max_of_med, slack_med_of_med, slack_min_of_med, sum_rows_m1, worst_dy
```

(`dx_*` = read off the emitted `.docx`; the rest = read off `PdfToWord.Table` / the writer;
`delta_050 = 0.5·Σ(rows−1)`, `delta_075 = 0.75·Σ(rows−1)` = the two possible per-row charges.)

**Result of the screen:**

* **0 of the 2 806 engine-visible predicates contain all 4 gains and no loss.**
* 367 engine-visible predicates contain all 4 gains — every one of them also contains at least one
  loss. The most selective such predicate, `n_tables ≥ 2`, selects 2 of the 4 gains, 0 losses and
  **38 of the other 73**.
* 416 engine-visible predicates contain no loss at all — every one of them misses at least 3 gains.
  The most selective is `delta_050 ≥ 120` pt (= `Σ(rows−1) ≥ 240`, `extent ≥ 3198` pt):
  it selects `324_loan_amortisation_schedule` alone, **0 of the other 73**, and misses the other
  three gains. `324` is the only document in the 82 with Σ(rows−1) ≥ 240 (next largest is
  `bank-statement-5-pages` at 120); it is an outlier on every "how much table" axis.
* The only separating single threshold in the whole screen is `med_dy ≥ 107.4` (FP 0, FN 0, 4 of the
  other 73) — i.e. Google's own measurement, not an engine-visible quantity.
* **No pair of engine-visible features separates them**: over all pairs of the 367 gain-containing
  predicates, 0 exclude all 5 losses. Adding `med_dy` to any of them does separate (7 636
  conjunctions, most selective 2 of the other 73) — again, that is Google's number doing the work.
* **Three** engine-visible terms do separate (270 conjunctions), the most selective being
  `frac(rows with slack < 2 pt) ≤ 0.20 ∧ distinct trHeight ≤ 2 ∧ max row pitch ≤ 29.0 pt`, which
  selects **46 of the 82 documents (42 of the other 73)**. On 9 labelled points that is a fit, not a
  separator: it accepts 56 % of the affected corpus and would gate 46 documents to fix 4.

### Where each named candidate specifically dies

| candidate | gains | losses | verdict |
|---|---|---|---|
| rows / Σ(rows−1) | 240, 5, 6, 4 | 5, 12, 6, 25, 11 | overlap at 5 and 6; only 324 is extreme |
| `w:trHeight` per row (min/med/max/distinct/CV) | 13.0 / 14.5 / 29.0; distinct 1–2 | 62.0 / 18.0 / 14.5 / 18.0; distinct 1–3 | `76` (14.5) and `40_devanagari` (14.5) are the same row pitch; `76` distinct 2 = `40_devanagari` distinct 2 |
| trHeight vs cell content slack (docx) | 4.0, 3.95, 15.0, 12.1 | 32.55, 8.2, 1.5, 8.0, 6.0 | `4.0` (gain) sits below `4.8` and `6.0` (losses); `12.1` (gain) above `8.2` (loss) |
| row slack `rowEdge[r+1] − cellY` (engine) | 4.10, 4.90, 15.20, 12.80 | 48.00, 8.28, 4.80, 8.11, 7.68 | `4.10` (gain) < `4.80` (loss); `12.80` (gain) > `8.11` (loss) |
| frac rows slack < 2 pt | 0, 0.20, 0, 0 | 0, 0.083, 0.833, 0, 0.455 | 0 on both sides |
| `t.rowStroke[r+1]` drawn on interior edges | 100 % on all 4 | 100 % on all 5 | constant — not a feature |
| `rowEdge[]` known (page's own edges) | 100 % | 100 % | constant |
| Σ row heights ÷ page height | 3.80, 0.12, 0.24, 0.16 | 0.44, 0.26, 0.12, 0.57, 0.26 | `0.12` and `0.26` appear on both sides |
| table extent ÷ page height | 3.80, 0.12, 0.24, 0.16 | 0.44, 0.26, 0.12, 0.57, 0.26 | same overlap |
| fitPage squeeze (per page) | 1.0 ×4 | 1.0 ×5 | constant 1.0 on all 82 (16 of the 82 are squeezed; none of the 9) |
| anchored shapes in cells | none | none | constant |
| merged cells (`gridSpan`/`vMerge`) | none | only `table-with-merged-cells` | one loss, no gain — selects 1 document |
| `n_tables` in document | 6, 1, 1, 1 | 1, 1, 1, 1, 1 | overlap |

---

## 4. Why no such quantity is likely to exist (the mechanism, measured)

The arm's whole effect on a document is `+0.5 pt × Σ(rows−1)` of table height, because `insideH`
was left drawn and the `w:pBdr` was added on top of it (attempt 47's own note; the 22 Dec
byte-edit measured the `insideH`-as-`w:pBdr` swap to remove a 0.75 pt/row charge, but this arm did
not remove `insideH`). That quantity is `delta_050` in the table above: 120.0, 2.5,3.0, 2.0 pt for
the gains and 2.5, 6.0, 3.0, 12.5, 5.5 pt for the losses — **it is smaller for three of the four
gains than for two of the losses.** Any engine-visible property that only predicts the row-height
effect therefore cannot rank the two groups the way Google did.

What Google's `med_dy` actually ranks is not that term at all: the gains carry 107–191 pt of
whole-document displacement (`76_devanagari_table`: 65 of 65 runs out, `every_run_out = true`,
uniform), the losses carry 9–21 pt of partial displacement. That is a renderer-level outcome of
the whole document, and nothing in the table model (row geometry, rowStroke, slack, trHeight,
squeeze, shape anchors, merges) tracks it: the strongest Spearman correlation between any of the
49 engine-visible quantities and `med_dy` over the 82 affected documents is `|rho| = 0.38`
(`distinct trHeight`, `-0.38`; `frac slack ≤ 0.5 pt`, `-0.34`; `max_rows`, `-0.32`).

---

## 5. Plain conclusion

* **No engine-visible predicate separates the 4 gains from the 5 losses.** Not a single threshold
  (0 of 2 806), not a pair (0 of all pairs of the 367 gain-containing predicates). The only
  separator is Google's `med_dy`, and it is not computable by the engine.
* A three-term conjunction can be fitted to the 9 labels
  (`frac(rows with slack < 2 pt) ≤ 0.20 ∧ distinct trHeight ≤ 2 ∧ max row pitch ≤ 29.0 pt`) and it
  selects 46 of the 82 affected documents — 42 of the other 73 — so it is a fit, not a filter, and
  it would rewrite the `word/document.xml` of 46 documents to reach 4.
* The one engine-visible quantity that is one-sided is the total affected row count:
  `Σ(rows−1) ≥ 240` (Δ ≥ 120 pt) selects `324_loan_amortisation_schedule` alone and nothing else in
  the corpus — but it
  is blind to the other three gains, which are ordinary 4–7-row tables indistinguishable from the
  five losses on every quantity measured.

---

## 6. Reproduce

```
bash tools/p2w-bench/corpus-fetch.sh
bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/corpus-convert.py --ensure          # HEAD .docx, 244/244
# TableProbe / SqzProbe: compiled against tools/engine-verify/out (javac from jdk-fetch.sh)
#   java -Dp2w.assets=<engine-verify>/libs/aar/assets -cp <CP> TableProbe <pdf>
#   java -Dp2w.sqz=1 -Dp2w.assets=... -cp <CP> SqzProbe <pdf> <outdir>
```

Scratch artefacts: `/scratch/work/feat.py` (docx features), `/scratch/work/batt.py` (docx battery),
`/scratch/work/agg.py` (engine probe aggregation), `/scratch/work/screen.py`,
`/scratch/work/screen2.py` (the 50-feature screen and the Spearman ranking),
`/scratch/work/pairs.py` (pair and triple conjunction search), `/scratch/work/TableProbe.java` and
`/scratch/work/engine-probe/SqzProbe.java` (probe sources). The clone is left clean: the probe file
was compiled in `tools/engine-verify/out` and then deleted from the tree, and
`tools/p2w-bench/TRACE.md` (touched by the build's trace hook) was restored with `git checkout --`;
`git status` in the clone is empty.

---

## Open questions

* The 28 Dec run reports 88 moved `word/document.xml`; my reconstruction from HEAD output gives 82
  (any table with `insideH` drawn and ≥ 2 rows). I did not rebuild the arm, so I cannot enumerate
  the 6 extra documents or check whether any of them is one of the 9 named. If the 6 are affected
  documents, the "other 79" denominators in §3 rise by at most 6 and no conclusion changes.
* Google's `med_dy` sign convention is taken from `verify_google.py` (`dy = g.ry − r.ry`, positive =
  the rendered text sits lower on the page than the source). Nothing in this report depends on it
  beyond describing the direction.
