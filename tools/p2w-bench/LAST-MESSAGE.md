# P2W Fixer - Run Report

**24 Dec 2026 · slot 11:00 -> 11:03 IST · 3 min** (report.py's own window)

## Stage: B (the frozen snapshot)

| | |
|---|---:|
| Google refused | **0** of 244 |
| LibreOffice refused | **0** of 244 |
| `snapshot.py` frozen rows | 68 · **20 open · 1 undecided** (was 24 open · 2 undecided at the start of this run) |
| `classpick.py` | refused: PENDING FIRST - 1 frozen row carries no attempt record (`defect-group:header-footer`) |

Stage A is clear (0 refused on both renderers). Stage B is the work: the 68 rows frozen on 07 Dec.
This run closed 4 of them, decided 1, and attempted 1 more.

## What this run did

**1. Five Google rows were stale behind a refusal record that was not the bytes the tree emits.**
`305_vaccination_certificate` carried `page_count_refused` (2 pages for 1, `word/document.xml`
`7647966d`) while the tree builds `110fce4e` - so `_done()` excluded it and `gverify --report` read
"239 verified ... 0 refused" over a store holding a refusal. The same stale record made
`pending.py`'s spent-row rule inert (`_refusals` was 1), which is why three regression rows at 5 of 5
attempts were still being handed out as work. Four more rows carried docxml the 05:41 corpus rebuild
no longer emitted. `gcheck.py` over release `p2w-remeas5-24dec` (suffix `remeas5-24dec`):
**5 of 5 scored, 0 refused, 0 became clean.** Google now **244 of 244 current**, 0 refused, 28 clean;
LibreOffice 244 of 244, 0 refused, 74 clean. Open frozen rows 24 -> 20 with no skip recorded.

**2. `defect-group:audit` attempt 1 of 6** - the group is an INFRA keyword bucket; its only unlanded
candidate is its own debug print (`DocxWriter.java:3539` printed `overTw = flowTw - budgetTw` beside
`writtenTw`). Changed to the written height, built, corpus converted 244/244: **0 of 244
`word/document.xml` moved**. It also cost the LO half its currency (LO records carry no `docxml`, so a
debug-only engine edit turns libreoffice from 244 of 244 current to 0 of 244). **Reverted.**

**3. `defect-group-big:text-position` attempt 7 of 10** - the downward auto line box,
`-Dp2w.autoEm=1.12` (every earlier arm went up). 215 of 244 document.xml moved; 54 of the 72 key
54 of the 72 key documents were scored before the 300 s call limit: **3 gained, 18 lost**
(the 18 passed every check before the arm and no longer do; net 28 -> 13 on the 54).
**REFUTED**, tree untouched.

**4. One instrument bug found, not fixed:** `gverify.collect()` stamps an arm record with the TREE
build's `docxml`, so an arm measured with `--build-from` reads as current on the tree - the report
printed "31 clean, 244 of 244 current" from arm bytes. The 54 arm records were restored from git.

**Patches in hand: 0. Landed: 0.** No engine byte changed this run; the tree is
`f909929be1cbc03c`.

## Sub-agents: 2 deployed

| Question | What it found |
|:--|:--|
| Is there a sub-family among the 44 docs failing only `18_displacement` that one safe change clears? | 4 clusters; cluster B (5 docs) needs the auto box SMALLER (em 1.112-1.132). No unrefuted lever in the ledger. The untried direction was autoEm below 1.15 - measured as attempt 3 and refuted. |
| What is left in `defect-group:audit` and `defect-group:header-footer`? | audit is an INFRA keyword bucket, 0 patches, its only candidate is its own debug print; header-footer's one patch is a JUnit guard, not engine. Neither has a landable engine change. |





## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 11 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9771** of 10592 (92.2%) on 243 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 28 were scored on the full 47-check set; the other 28 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 4 deployed vs no FINDINGS filename carries 401 trifold thir, header-footer an - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       28 clean of 211 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 212 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-23T01:03:17 (29 h ago); gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:08 | **reverted** | 0/None | ATTEMPT 3 of 3 (24 Dec, this run) - THE CLAIMED FLAG. Change: PdfToWord.toParagraphs claim loop set b.mate=true (a CLAIM treated as an attachment) -> new Line.claimed; mate is set only in addRowMates where a row-mate is really attached, so a claimed line whose owner never started a one-line paragrap |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> Nothing moved because the one arm that DID move something was refused by the second gate.
> The flow-text arm (-Dp2w.flowBox, DocxWriter.anchorBox -> flowFromBox) made
> 20_numbered_list_separate_column_txtpos clean in Google AND LibreOffice (36/42 -> 42/42) and
> lifted admit-card 42/47 -> 43/47, with no Google regression on any of the 5 documents it touched.
> It also cost admit-card one LibreOffice check (46/47 -> 45/47, 59_shape_anchor newly failing), and
> a document that gets worse is not landed. The same measurement refuted the arm as the colour
> row's fix at all: only 1 of the 34 Google-only 13_text_colours failures is written through
> anchorBox; the coloured stamp text goes out through anchorAt()/frameOf().
>
>
>
>
> Accounts share 6% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 11:14** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `eq-inline-01 txt third variant` |  | - | - | not recorded |
| `401 trifold third arm` |  | - | - | not recorded |
| `18_displacement sub-family cluster read` | Research | 11:47 | - | not recorded |
| `header-footer and audit group read` | Explore | 11:47 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 11:00 → 11:03 · 3 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 3 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 1 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **1 min** | `######################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 154. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 154 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
