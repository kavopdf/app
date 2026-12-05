# Fixer report - 2026-12-05 10:02

```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 10:02 → running IST · 50 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **8** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 16.5 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **236** scored re-measured on this engine (ebbffd9f8191d9ca) - every row was measured on `80af8cbfd6c3df35` (236 of 236), newest 2026-12-05T03:09:49. **71** of the 236 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 236 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (55 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |


## Which stage, and how much of it closed

| | |
|---|---:|
| Stage worked | **Stage 1** - the non-fixing items, in the fixed order |
| Stage 1 rows live at the start | **15** - 4 `[unlanded-finding]` + 8 `[txt-unmeasured]` + 2 `[agent]` + 1 `[measure]` |
| Stage 1 rows closed this run | **0** |
| Stage 1 rows still live | **15** |
| Stage 2 rows live | **40** - 31 `[regression]`, 8 `[page-count]`, 1 `[regression-txt]` |
| Stage 2 rows closed this run | **0** |
| `[regression-proxy]` rows | 53 - not work, each closed by a measurement |
| Documents moved | **0** |
| Attempts | **4 candidate patches measured**; 1 recorded with `attempt.py` |

No Stage 1 row closed because every one of the 4 `[unlanded-finding]` rows is blocked by the same
gate leg, and the 8 `[txt-unmeasured]` rows were proven last run to be engine defects needing OCR on
the SOURCE side, not a measurement. This run spent its slot on the thing that blocks the rest.

## Why nothing moved, in this run's own words

> **The one document that refuses every commit was attacked four times today and every candidate is refuted. That is why nothing moved, and the fourth refutation is the useful one.**
>
> **1. Four spellings of "measure the advance better", four refutations.** `price-list-2col-dense-right-aligned` is the only `t13` regression in the tree and it blocks `regress.py --check`, which blocks the 4 `[unlanded-finding]` patches. Candidate A (uniform end column per table column) fixed the target and broke `360_restaurant_menu` `t02` 100 -> 33. Candidate B (same, capped at the drift `t02` forgives) was corpus-safe and inert — the target did not move. Candidate C (fit the advance from the model's cell rectangles, document-wide) fixed the target and broke `form16-part-b` `t02` 100 -> 80, moving 45 documents. **Candidate D, this run** (the same fit scoped to ONE table inside `appendTable`, clamped to `[0.65, 1.0]x` the document ruler, 8 samples minimum) fixed the target — `t13` passes, `t02` 97% on 164 pairs — and cost **61 new failures**. Corpus `.txt` clean went **226 -> 172 of 244**. It is the worst of the four, and it was built specifically to be the narrowest.
>
> **2. The reason is structural and it is now written down.** `verify_txt` computes a document's EXPECTED column from the source PDF's x divided by the **same 0.6 em ruler the writer uses**. So `t02_position` does not score "is the text where the page drew it", it scores "does the `.txt` column equal the source column under the shared ruler". Narrow the writer's ruler for a table and every one of that table's columns lands at a larger number than the checker expects, so `t02` fails on the whole table. The 61 new failures are almost all `t02_position` and they are the tables: stamps, invoices, payslips, marksheets, GST invoices, `374_org_chart`, `403_crossword_puzzle`. **The advance estimate is not a free parameter.** See `FINDINGS/TXT-RULER-IS-SHARED-WITH-THE-CHECKER-4-CANDIDATES-REFUTED-05DEC-fixer.md`.
>
> **3. And the alternative does not exist either, which is why the push is not the bug.** A `.txt` is one character per column. Cell 0 of that page is 147 pt wide, holds a 44-character label, and the ruler calls the box 30 columns. The label cannot fit in 30 columns without losing 14 characters, and the figure after it cannot start at its own column without landing on them. The push in `forwardRow()` (`TxtWriter.java:1190`) is the only thing keeping those two cells from welding into one word. D1's diagnosis is right — the push is 49% of the bad `t02` pairs and `360_restaurant_menu` reading 100% on 9 pairs while 60 of its cells are 28 columns off is real — but its remedy is not a constant and not a fit. It is that a cell whose text overruns its own box must be **emitted the way the page laid it out** (wrapped, or a second output line), so the figure after it keeps its column with no push at all.
>
> **4. The gate cannot be opened by a ruler change, and it could not be opened this run for a second reason.** `regress.py --check` refuses on two legs: the `t13` regression, and `ENGINE CHANGED (docx)` — `RANKING.csv` was measured on `80af8cbfd6c3df35` and the tree is `ebbffd9f8191d9ca`. `score-slice.py --status` reads **0 of 243 scored**; a full score is ~43 minutes and this slot did not contain it. `measure_gate.py` says NOT READY for the same reason. So even a perfect `t13` fix could not have been stamped today.

### The run before this one said

> Three measurements, and the first one is why no patch landed.
>
> **1. The gate's one regression is the engine, not the baseline artifact the last commit called it.**
> `regress.py --check` refuses every commit today on `price-list-2col-dense-right-aligned`, `t13` going
> pass -> fail. Commit `67c9e5dc` calls it "one baseline artifact left". A 2x2 experiment separates the
> ruler from the output: baseline engine + old ruler **PASS**, baseline engine + current ruler **PASS**,
> HEAD engine + old ruler **FAIL**, HEAD engine + current ruler **FAIL**. Changing the ruler never moves
> the verdict; changing the output moves it in both. It is a real regression from the row-format rewrite
> `b8447c4a`, and the baseline row is correct. Method and all four cells in
> `FINDINGS/TXT-T13-IS-AN-ENGINE-REGRESSION-NOT-A-BASELINE-ARTIFACT-05DEC-fixer.md`. **This is why the
> 4 `[unlanded-finding]` patches could not land: the gate that refuses them is this row.**
>
> **2. Eight of the 71 "clean" documents are clean because 32 of their 41 checks compared nothing.**
> The eight image-only documents have no text layer, so `04_chars_missing`, `18_displacement`,
> `23_line_pitch`, `25`-`28`, `34a/b/c` and 22 others pass on an empty denominator. `41/41 passed` is 32
> empty comparisons plus 6 real ones. Across the corpus this is the instrument's normal state, not its
> edge case: `40_link_targets`, `52_outline` and `60_text_column_right_edge` each passed comparing
> nothing on **235 of the 236** scored documents, and the median document carries 16 vacuous passes. Census in
> `FINDINGS/VACUA-01-VACUOUS-PASS-CENSUS-236-OF-236-05DEC-fixer.md`.
>
> **3. All eight `[txt-unmeasured]` documents are engine defects, not unmeasurable rows.** Each is one
> page, one full-page image, 0 fonts, 0 text characters; OCR at 300 DPI recovers 272-658 characters at
> 0.95-0.98 confidence. `TxtWriter` keeps only text blocks (`TxtWriter.java:152`), so the engine writes a
> 0-byte `.txt`. The remedy is not "OCR, then re-measure": `applicable` is computed from the SOURCE PDF,
> so OCR written into the `.txt` still scores 0/12 - the OCR has to reach the source side. Verdicts in
> `FINDINGS/TXT-A-01-SCAN-8-ARE-ENGINE-DEFECTS-05DEC-fixer.md`.

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **16.5 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **219** (92.8%) |
| Failing at least one check | **17** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `T13-EMIT` | the row-emit path for a page row spanning two side-by-side tables, and the smallest change that restores t13 without breaking t02 | 10:07 | - | 23 min |

It corrected the brief (the path is `TxtWriter.appendTable/placeRow/forwardRow`, not `PdfToWord`) and returned three corpus-scored candidates, all refuted. Its measurements are the first three rows of the table in the finding.

## Timing

| | |
|:--|:--|
| Slot window | 10:02 → running · 51 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 2 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `###` |
| report - the report and the chain | **5 min** | `###################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

**Do not re-open the advance-fit family.** Four candidates, four refutations, numbers in
`FINDINGS/TXT-RULER-IS-SHARED-WITH-THE-CHECKER-4-CANDIDATES-REFUTED-05DEC-fixer.md`. The ruler is
shared with `verify_txt`, so it cannot move in the writer alone.

1. **Stage 1, the gate's docx leg.** `python3 tools/p2w-bench/score-slice.py` repeated until DONE (~43 min, 0 of 243 scored now), then `rank.py`, then `regress.py --stamp --only docx`. Nothing can be stamped until this is done, whatever else is fixed.
2. **Stage 1, `t13` - but by splitting the row, not by widening the ruler.** A cell whose text overruns its own box must be emitted the way the page laid it out (wrapped, or a second output line) so the figure after it keeps its column with no push. The push at `TxtWriter.java:1190` is the symptom; `placeRow`/`PULL_MAX` cannot help because `rowFloor(0) == 0`.
3. **Stage 1, the 4 `[unlanded-finding]` rows** land the moment the gate opens - they are measured and only landing is left.
4. Stage 2 (40 rows) is untouched and starts only when Stage 1 is empty.


---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
