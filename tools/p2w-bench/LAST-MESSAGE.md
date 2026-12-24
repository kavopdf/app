# P2W Fixer - Run Report

**24 Dec 2026 · slot 14:52 → running IST · 51 min**

## Stage B - what this run did

Stage B (both refusal counts 0: Google 0, LibreOffice 0). The gate is the frozen snapshot: 20 of 68
frozen rows still open.

**Landed** (tools only, no engine change, no document moved):
`pending.py` + `findings-group.py` now ask the stores before trusting a group's prose `closed` flag.
A group whose own document still fails a check whose id carries the group's own key is re-filed as an
open defect group, so it keeps the attempts its size earns instead of one verification attempt.
Before: `defect-group-closed:symbol`, attempts 1 of 1. After: `defect-group:symbol`, attempts 1 of 6.
`defect-group-closed:ocr` and `defect-group-closed:line-order` stay closed.

**Attempt:** `defect-group:symbol` attempt 1 - outcome `lead`. Gates: `regress.py --check` PASS, txt
gate PASS, `selfcheck.py --save` exit 0.

**Subagents (2):** `defeA-06` - the `ocr` group has no check-moving lever left (its eight scans are
clean in both renderers), and it caught that the first, looser rule re-opened `ocr` on a false
positive. `defeB-07` - Prakashan's `t03_symbols` / `t07_symbol_counts` come from the checker's source
side (the font's `/ToUnicode` omits 31 codes); a guard in `verify_txt.glyph_truth()` measures the
three checks green on the committed .txt, not landed (blast radius measured on 34 PDFs only).



## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 9 min |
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
| **Self-check** | **2 disagreement(s)** - run window: RUN.json says this run began at 14:52 vs TIMELINE.jsonl records the claim at 13:30, so the window was reset and the duration is short; charter: FIXER-BRIEF says: today       28 clean of 211 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 212 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-23T01:03:17 (33 h ago); gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 15:23 | **lead** | None/None | ATTEMPT 1/6 (24 Dec) - A GROUP FILED CLOSED BY PROSE WHILE ITS OWN DOCUMENT STILL FAILS ITS OWN CHECK IS NOW RE-FILED OPEN FROM THE STORE. Change: findings-group.py gains bodies_by_topic() + closed_is_measured(); pending.py gains _closed_group_refuted() and consults it before trusting _g['closed'].  |

## Why nothing moved, in this run's own words

> Nothing moved because this run made no engine change and the one change it did land is a gate fix.
> The row worked was `defect-group:symbol`, a frozen Stage B row whose own verification had failed on
> 23 Dec: `findings-group.py` marks a group `closed` from a keyword scan of the finding files, and
> pending.py trusted that flag as if it were a measurement — so a group whose own document still fails
> its own check was carried as `defect-group-closed`, a kind skip.py gives ONE attempt, and the first
> verification attempt auto-skips it. Measured before: pending.py listed `defect-group-closed:symbol`,
> attempts 1 of 1. Measured after: `defect-group:symbol`, attempts 1 of 6, with the `why` naming the
> document and the two checks (`Prakashan_Print_Fidelity_Handbook` fails `t03_symbols`,
> `t07_symbol_counts`). No document went clean because no engine file was touched: the frozen snapshot
> still reads 20 of 68 open and Google clean is still 28 of 244.
>
> The first cut of the rule was too loose and re-opened `defect-group-big:ocr` on a false positive —
> a subagent measured that all eight scans the group is about are 41/41 in both renderers today. The
> rule was narrowed to accept only a check whose id carries the group's own key, and `ocr` went back
> to closed. That narrowing is the second commit of this run.

### The run before this one said

>
>
>
>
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

Accounts share 12% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 14:29** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-06` | which single unlanded change is the most promising n | 15:33 | 15:33 | not recorded |
| `defeB-07` | why does t03_symbols/t07_symbol_counts fail on Praka | 15:42 | 15:42 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 14:52 → running · 51 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 14 |
| Longest silence | **20.9 min** — from 14:54:32, after `corpus-slice: 1 of 1 converted` |
| Silences over 2 min | 3 |
| Time with no tool call | **47 min of 49 = 96%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **46 min** | `#####################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 155. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 155 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*