# FINDING — the "hairline line box" construct as a discriminator for Google page-count refusals

**Run:** 16 Dec 2026, agent run, read-only. Repo `kavopdf/app` cloned to `/scratch/work/CS`.
**Question:** does the count of body-level `w:line="1" w:lineRule="exact"` paragraphs in an emitted
`.docx` separate the documents Google refuses on page count from the ones it renders cleanly —
across the whole corpus, not the three documents that suggested the idea?
**Answer:** **No.** It is not a discriminator. Numbers below.

---

## 1. What was actually run, and what was not

| Step | Ran? | Result |
|---|---|---|
| `git clone` + read `tools/p2w-bench/OWNERSHIP.md` | yes | read in full before any other action |
| `bash tools/p2w-bench/build-engine.sh` | yes | built in 7 s; `ConvertAll` ready. JDK fetched from Adoptium, PDFBox-Android from Maven |
| `bash tools/p2w-bench/corpus-fetch.sh` | yes | **244 PDFs, 244 scored in RANKING.csv, 0 missing** |
| `python3 tools/p2w-bench/corpus-convert.py --ensure -j 6` | yes | **244/244 converted in 1.6 min**, cached for engine `7cef7b3b4a2da27c` |
| hairline count over all 244 emitted `.docx` | yes | own script, XPath-style walk over `word/document.xml` (lxml) |
| join to committed Google verdicts | yes | `benchmarks/gverify/*.json`, **244 of 244 on engine `7cef7b3b4a2da27c`** — the same fingerprint the tree I built produced. No stale-engine clock. |
| join to committed LibreOffice verdicts | yes | `benchmarks/gverify-lo/*.json`, 244 of 244, same engine |
| re-upload to Google / re-measure Google | **not run** | the Google verdicts are the committed store, dated 2026-12-15 16:01 |
| raise hairline to 4.0–5.5 pt and re-render | **not run** | taken as given from the prior investigation; this run tests the *discriminator*, not the *fix* |

Because the engine fingerprint of my build equals the fingerprint on all 244 Google verdicts, the
join is against the engine I measured, not a fossil.

## 2. Method — what "body-level hairline" counts

For each `p2w/out/<name>.docx`, `word/document.xml` is parsed and every `w:p` is classified by its
ancestor chain:

* **body-level** — no `w:tbl` ancestor and no `w:txbxContent` ancestor;
* **in-table** — a `w:tbl` ancestor (reported separately, not in the headline number);
* **in-textbox** — a `w:txbxContent` ancestor but no `w:tbl` (reported separately).

A paragraph is a hairline iff its `w:pPr/w:spacing` carries `w:line="1"` **and**
`w:lineRule="exact"`. Cross-check on three documents: raw XML occurrence count of
`w:line="1" w:lineRule="exact"` equals body + table + textbox from the walk
(041122: 598 = 30 + 568 + 0; 416: 299 = 299 + 0 + 0). The walk is correct.

Definitions of the two groups, taken from the committed verdicts:

* **(a) page_count_refused** — `status == "page_count_refused"` in `benchmarks/gverify/*.json`. **n = 9.**
* **(b) Google renders at the source page count, no page-count check failed** —
  `status == "ok"`, i.e. `01_page_count` passed. **n = 235.** (A page-count failure is not a row in
  `failed`; it converts the record's `status`, which is why `status == "ok"` *is* the page-count pass.)

## 3. Distribution of body-level hairline count

| body-level hairline count | (a) page_count_refused (n=9) | (b) Google at source page count (n=235) |
|---|---|---|
| 0 | **3** (33 %) | 131 (56 %) |
| 1 | 1 | 85 |
| 2 | 0 | 13 |
| 3 | 2 | 2 |
| 4 | 0 | 2 |
| 5–10 | 0 | 1 (count 6) |
| 11–100 | 3 (26, 30, 31) | 0 |
| > 100 | 0 | **1 (count 299)** |
| **min / median / mean / max** | **0 / 3 / 10.4 / 31** | **0 / 0 / 1.8 / 299** |

The two distributions overlap completely below 4, and the single largest body-level hairline count in
the whole corpus — **299** — belongs to a document Google renders correctly
(`416_many_tiny_pages`, the exempt document). The maximum of group (b) is 9.6× the maximum of group (a).

### 3b. Group (a) in full, with the LibreOffice control

| document | body hairline | body paras | table hairline | Google pages | source pages | LibreOffice pages |
|---|---|---|---|---|---|---|
| script-devanagari-heavy-08 | 0 | 12 | 0 | 2 | 1 | 1/1 |
| itr-computation-with-slab-table | 0 | 10 | 25 | 2 | 1 | 1/1 |
| price-list-right-aligned-amounts | 0 | 7 | 0 | 2 | 1 | 1/1 |
| 300_prescription_rx | 1 | 16 | 3 | 2 | 1 | 1/1 |
| eq-matrix-05 | 3 | 25 | 38 | 2 | 1 | 1/1 |
| 330_cad_drawing_sheet | 3 | 9 | 8 | 2 | 1 | 1/1 |
| Prakashan_Print_Fidelity_Handbook | 26 | 139 | 9 | 12 | 10 | 10/10 |
| 041122-Account_Opening_Form | 30 | 403 | 568 | 12 | 9 | 9/9 |
| Account_Opening_Form_Fillable_filled | 31 | 397 | 560 | 12 | 9 | 9/9 |

Two things this table says that the aggregate does not:

1. **The three documents with 26–31 body hairlines are exactly the three the prior investigation
   hand-picked** (041122, Account_Opening_Form_Fillable_filled, Prakashan). The construct does not
   *discover* them — it re-describes them. Its hits and the prior finding's sample are the same set,
   which is what a construct that has not been tested outside its own sample looks like.
2. **The other six refusals carry 0–3 body hairlines.** A rule that fires only on high counts cannot
   reach them at all. This is not a threshold-tuning problem: a document with 0 body-level hairline
   boxes has nothing for the "raise the hairline" fix to raise, so the mechanism cannot explain those
   six refusals even in principle.

### 3c. The LibreOffice control

LibreOffice page count equals the source page count for **all 244 documents, 0 exceptions**, on the
same engine. So LibreOffice honours the 0.05 pt box in every document, refused or clean — the
premise of the construct (LO honours it, Google does not) is confirmed corpus-wide, and it is
*equally true of the clean documents*. "LibreOffice agrees with the source" is therefore
244/244 and carries no discriminating information at all.

## 4. Threshold analysis

Rule evaluated: **predict "Google refuses on page count" iff body-level hairline count ≥ T.**

| T | TP (of 9) | FN | FP (of 235) | TN | recall | specificity | accuracy | Youden J |
|---|---|---|---|---|---|---|---|---|
| ≥1 | 6 | 3 | 104 | 131 | 0.67 | 0.56 | 0.561 | 1.224 |
| ≥2 | 5 | 4 | 19 | 216 | 0.56 | 0.92 | 0.906 | 1.475 |
| **≥3** | **5** | **4** | **6** | **229** | **0.56** | **0.97** | **0.959** | **1.530** (best J) |
| ≥5 | 3 | 6 | 2 | 233 | 0.33 | 0.99 | 0.967 | 1.325 |
| ≥10 | 3 | 6 | 1 | 234 | 0.33 | 0.996 | 0.971 | 1.329 |
| ≥20 | 3 | 6 | 1 | 234 | 0.33 | 0.996 | 0.971 | 1.329 |
| ≥26 | 3 | 6 | 1 | 234 | 0.33 | 0.996 | 0.971 | 1.329 |
| ≥31 | 2 | 7 | 1 | 234 | 0.22 | 0.996 | 0.967 | 1.218 |
| ≥32 | 0 | 9 | 0 | 235 | 0.00 | 1.000 | 0.963 | 1.000 |

**False positives and false negatives by name.**

* T ≥ 3 (best Youden): FP = `416_many_tiny_pages`, `legal-pleading-us-01`,
  `gst-invoice-multipage-item-table`, `324_loan_amortisation_schedule`, `bank-statement-5-pages`,
  `412_page_labels_roman`. FN = `script-devanagari-heavy-08`, `itr-computation-with-slab-table`,
  `price-list-right-aligned-amounts`, `300_prescription_rx`.
* T ≥ 10 … ≥ 26 (best accuracy, flat plateau): FP = `416_many_tiny_pages`. FN =
  `script-devanagari-heavy-08`, `itr-computation-with-slab-table`, `price-list-right-aligned-amounts`,
  `300_prescription_rx`, `eq-matrix-05`, `330_cad_drawing_sheet`.
* T ≥ 2: FP = 19 documents, headed by `newspaper-2col-fullwidth-headline`, `416_many_tiny_pages`,
  `academic-paper-ieee-2col-abstract`, `very-long-single-column-table`, `602_bookmarked_annual_report`,
  `legal-pleading-us-02`, `323_credit_card_statement`, `one-page-rotated-180-degrees`,
  `322_mutual_fund_factsheet`, `landscape-page-inside-portrait-document`, … FN = the four above.

No threshold has both recall and specificity above 0.6. There is **no separating gap in the data** —
group (a) has 0,0,0,1,3,3,26,30,31 and group (b) has 0,1,2,3,4,6,299. The point that maximises the
Youden index (T = 3) leaves 4 of 9 refusals unexplained and wrongly flags 6 clean documents.

### 4b. The baseline it must beat

* **"all N of these documents break"** (predict refusal for every document): TP 9, FP 235, TN 0 —
  recall 1.00, specificity 0.00, accuracy **9/244 = 0.037**. Any threshold above T = 0 beats this on
  accuracy trivially; that is not the interesting comparison.
* **"no document breaks"** (majority class — every document passes): accuracy **235/244 = 0.963**.
  This is the baseline that matters, and the honest statement is:
  * the *best-Youden* threshold (T = 3) scores **0.959 — worse than doing nothing**;
  * the *best-accuracy* threshold (T = 10–26) scores **0.971**, which beats "none break" by
    **2 documents out of 244**, while achieving a recall of **3/9 = 0.33**. That is one true positive
    (416) traded for three of the four misses, not discrimination.

**Lift, stated fairly.** At T ≥ 10 the precision is 3/4 = **0.75** against a base rate of 9/244 =
**0.037**, a ~20× enrichment. The construct is therefore not worthless as a *flag* — but it is a flag
over four documents, three of which were already known, and it fires on a document Google renders
correctly. A flag is not a discriminator.

**Uncertainty.** With 9 positives, recall 3/9 has a 95 % Clopper–Pearson interval of 0.075 – 0.70.
Nothing in this data supports a claim about the population of refusals finer than
"some of them, not reliably".

### 4c. Normalisations tried, in case the raw count was the wrong statistic

| statistic | best result |
|---|---|
| body hairline ÷ source pages ≥ 3 | TP 4/9, FP 6/235 |
| body hairline ÷ body paragraphs ≥ 0.20 | TP 1/9, FP 28/235 |
| body hairline ÷ body paragraphs ≥ 0.30 | TP 1/9, FP 14/235 |
| in-table hairline count (context only) | (a) min 0, median 9, max 568; (b) min 0, median 0, max 120 — overlap is total |
| textbox hairline count | 0 in all 244 documents — no signal available |

Density and fraction make it worse, not better. `041122` and `Account_Opening_Form_Fillable_filled`
are 403- and 397-paragraph forms, so their *fraction* of hairline paragraphs (0.075) is far below
small clean documents that are 100 % hairline (e.g. `416`: 299 of 1199 body paragraphs).

## 5. Verdict

**The "hairline line box" construct is NOT a discriminator for Google page-count refusals.**

* It has **zero separation** at the low end: 6 of the 9 refused documents carry 0–3 body-level
  hairline paragraphs, the same range that holds 231 of the 235 clean documents.
* Its only "high" region is 3 documents, and those 3 are exactly the ones the prior investigation
  already selected by hand — so this test does not confirm the construct, it confirms that the
  construct describes its own sample.
* The single highest count in the corpus (299) is a document Google renders correctly, which is the
  construct's own strongest counterexample.
* The best threshold by Youden index (≥3) is **worse than the trivial "no document breaks" baseline**
  (0.959 vs 0.963). The best-accuracy threshold (≥10) beats that baseline by 2 documents out of 244
  while missing two thirds of the refusals.
* By mechanism it cannot do better: a document with 0 body-level hairline boxes has no hairline to
  raise, so 3 of 9 refusals (33 %) are outside the construct's reach before any threshold is chosen.

**What this does not falsify.** The prior investigation's specific result stands: on 041122,
Account_Opening_Form_Fillable_filled and Prakashan, raising only the body-level hairline boxes to
4.0–5.5 pt drives LibreOffice to exactly 12/12/12. Those documents do carry 30, 31 and 26 body
hairlines, and the LibreOffice control here (244/244 page counts correct) is consistent with
LibreOffice honouring the 0.05 pt box everywhere. What is falsified is the generalisation — the step
from "this construct is present in three refused documents" to "this construct identifies refused
documents". It does not. The other six refusals are a different defect class and will not be closed
by touching the hairline.

**Recommendation for the pipeline.** Do not write a hairline-count rule, threshold, detector or
ratchet. Do not use the count as a triage signal for `[page-count]` rows: at the only threshold that
beats the null it selects 4 documents, 3 already fixed by hand and 1 (`416_many_tiny_pages`) that
Google renders correctly. If the three high-count documents still need the 4.0–5.5 pt change, land
it as a *fix for those documents' own geometry*, measured on both renderers, and record in
`ATTEMPTS.json` that the construct was tested corpus-wide on engine `7cef7b3b4a2da27c` and does not
generalise.

## 6. Reproduce

```
git clone https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/build-engine.sh                       # 7 s
bash tools/p2w-bench/corpus-fetch.sh                       # 244/244, 0 missing
python3 tools/p2w-bench/corpus-convert.py --ensure -j 6    # 244 converted, engine 7cef7b3b4a2da27c
python3 /scratch/work/count_hairline.py                    # -> /scratch/work/hairline_counts.json
python3 /scratch/work/analyse.py
```

No commit, no push, no upload, no deletion. `build-engine.sh` appends to `tools/p2w-bench/TRACE.md`
and `RUN-LOG.md` (and prunes two stale rows from them while doing it); both files were restored to
HEAD afterwards, so `git status` on the clone is empty.

**Not measured in this run:** Google's own render of any document (committed verdicts of
2026-12-15 16:01 were used); the hairline-raising mutation; any page count from LibreOffice
re-rendered by this run (the committed `gverify-lo` store was used, same engine fingerprint).
