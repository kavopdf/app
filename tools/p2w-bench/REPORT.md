# Fixer report - 2026-12-23 05:14

```
# P2W Fixer - Run Report

**23 Dec 2026 · slot 05:14 → running IST · 44 min**

> **eq-matrix-05** improved — 1.00 → 0.00. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **26** |
| Clean across **all** engines | **26** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 46 documents |
| 3 or more | 125 documents |

## Progress

| Check-instances passing | **9698** of 10544 (92.0%) on 242 documents |
| Check-instances still failing | **846** |
| Kept attempts vs documents clean | **23** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries Tami1-01, Tami2-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       8 clean of 164 scored in Google;  235 clean of 244 in txt vs the stores say: ['today       8 clean of 164 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Restamp proof | 57 restamped row(s): 57 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 2 row(s) on an older engine, queued for re-measure (242 current: 242 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:39 (112 h ago); gate watermark: 23 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **2** — 3 attempt(s), 2 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **26** of the **242** re-measured on this engine - **2** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 2 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `t12_word_invention` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:29 | **kept** | 3/None | zero-advance glyph beside its own twin added to the dup_chars census in glyph_truth(); t01 and t07 both subtract that census. script-bengali-02, script-kannada-05, script-malayalam-06 all 2->0 failing checks. Full-corpus diff: 3 better, 0 worse. txt 235->238 of 244. commit 380b4ef93 |
| 05:40 | **kept** | 1/None | attempt 2 on the same row, different approach after attempt 1 proved the same-span rule finds nothing on a split line. Added two measured shapes: zero-advance phantom at its span trailing edge with an inked twin on the same baseline (tamil U+0B95, phantom at 418.60 w=0, twin at 428.29 w=9.394, diffe |
| 05:57 | **kept** | 1/None | t12 charged the writer for a character the source census holds as a control code. eq-matrix-05: source U+0015 x1 and U+0014 x1 where the .txt carries the '[' and ']' the page draws (source line '\x15 \x14x' vs txt '[      ]'). Forgive non-alphanumeric surplus up to the number of control codes the pa |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Two attempts landed and both were on the .txt half, where 8 documents stood between the product and
> its exit condition and 4 are now clean. Nothing was attempted on the docx side, and that is the gap in
> this slot: `pending.py`'s own first rows are `[regression] eq-display-02` and two more at 5 of 5
> attempts, then `[open] 401_trifold_brochure` at 2 of 3. I chose the .txt class over row 4 because a
> census defect provably shared by four documents is worth more than one document, and because
> `18_displacement` — which alone fails 206 documents and is the wall in front of Stage C — has no arm I
> could build and measure inside this slot without a full Google re-measure.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 05:47** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Tami1-01` | which of the 2 missing Tamil characters is a real .t | 05:53 | - | - |
| `Tami2-01` | both missing chars are census false positives: /Actu | 05:53 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 05:14 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 78 |
| Longest silence | **11.7 min** — from 05:29:01, after `attempt.py: recording an attempt` |
| Silences over 2 min | 5 |
| Time with no tool call | **29 min of 42 = 70%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `######` |
| build - compiling the engine | **4 min** | `##` |
| fix - diagnose and change the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **19 min** | `###########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 215. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 215 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
