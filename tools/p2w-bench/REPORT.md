# Fixer report - 2026-12-24 23:01

```
# P2W Fixer - Run Report

**24 Dec 2026 · slot 23:01 → running IST · 44 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **29** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 10 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **40** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 100 documents |

## Progress

| Check-instances passing | **9707** of 10503 (92.4%) on 241 documents |
| Check-instances still failing | **796** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeA-08, defeB-08 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       28 clean of 212 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 211 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gverify: 3 row(s) on an older engine, queued for re-measure (241 current: 241 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-23T01:03:17 (41 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **241** re-measured on this engine - **2** of the 243 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 2 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **1** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:33 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nothing moved a Google clean document this run, and the reason is the row.
>
> **What this slot did that landed is a measurement fix, not a document fix.** `gverify.collect()`
> stamped an arm verdict with the TREE build's `docxml`, so a record measured on an arm read as current
> for ever — the 24 Dec finding measured the consequence: `--report` printed 31 clean where the tree's
> own bytes were 28. Fixed in six places and committed (`3b497143a`), verified end to end on an arm
> docx of `401_trifold_brochure`. It moves no document; it stops the clean count from lying.
>
> **The attempt was on `defect-group:colour` (frozen row, 1 -> 2 of 6), and it is refuted.** The
> flow-text arm (`anchorBox` -> `flowFromBox`) that attempt 1 left one LibreOffice check short was
> re-tried with an empty anchored box added so the shape survives. Measured: the gate recurses without a
> `ThreadLocal` guard — 23 of 244 documents die with `StackOverflowError`; with the guard, 44 of 244
> `word/document.xml` move (attempt 1 reported 5, so its number does not describe this construct), and
> 12 documents lose a LibreOffice check — `admit-card`'s `59_shape_anchor` is NOT restored by the empty
> anchor, and `magazine-2col-pullquote-spanning` loses `01_page_count`. Twelve documents worse is a
> refusal on the secondary gate, so the engine is reverted and the corpus build is untouched.
>
> What would move Google is still the 44 documents that fail `18_displacement` and nothing else, and
> the frozen rows that own it are measured and refuted (autoEm 1.20 global, 1.20 per-face, 1.12
> downward, the per-face table at flow sites — 0 of 244 moved). This slot did not re-propose a refuted
> dose. The other frozen rows are untouched, and the two sub-agent reads this run named which of the 19
> are dead and which is cheapest to close (`open:401_trifold_brochure`, at limit-1).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 23:41** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-08` | the 8 refuted attempts and one untried arm (per-face | 23:43 | - | - |
| `defeB-08` | all 7 attempts were instrument fixes; no corpus patc | 23:43 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 23:01 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 88 |
| Longest silence | **5.9 min** — from 23:11:01, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **16 min of 41 = 41%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | round.py reports "0 agent(s)" for this run, but two subagents were deployed through the delegation tool (defec |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `#######` |
| build - compiling the engine | **19 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `###` |
| record - attempt, handoff, class rows | **2 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 156. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 156 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
