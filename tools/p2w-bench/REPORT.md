# Fixer report - 2026-12-05 00:02

```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 00:02 → running IST · 0 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **70** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **35** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **4861** of 5133 (94.7%) on 118 documents |
| Check-instances still failing | **272** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **70** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 70 were scored on the full 47-check set; the other 56 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - run window: RUN.json says this run began at 00:02 vs TIMELINE.jsonl records the claim at 22:59, so the window was reset and the duration is short; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  220 clean of 236 in txt vs the stores say: ['today       70 clean of 236 scored in Google;  220 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **44** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.23%** — mean 6.71 → 7.67 |
| Regressions | **79** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **38** of the **118** re-measured on this engine - **118** of the 236 scored are still on an older engine, and **32** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 118 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **31** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (55 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Nothing was kept because the engine in the tree cannot be committed, and this run spent its slot
> measuring the engine instead of patching it.
>
> The hook installed by tools/install-gate.sh refused every commit: the docx table was measured on
> 070054f9fae91c57 and the tree is ea8e0248e6d72c51, because two engine commits (0f1abfc7, 5f025c38)
> landed after the last corpus pass at 16:35 without one. A fixer that patches on top of that can
> measure a change and cannot land it, so the measurement came first.
>
> 243 of 244 documents were scored on the current engine in ~26 minutes of score-slice.py. rank.py
> reports no regression against the 15 Nov baseline, and regress.py --check reports three against the
> last committed table: eq-inline-01 3.36 -> 6.16, eq-display-02 4.35 -> 9.54, eq-fraction-03
> 31.73 -> 31.83. All three are equation documents, and the commit that most likely caused them added
> attachSuperscripts(), which folds a raised small glyph into its line - an exponent is exactly that,
> and the commit's own message already reports one instance of the cost (eq-mixed-06 t02_position
> 91 -> 88). google_safe.py --corpus --check refuses the same engine independently: one document gained
> w:spacing-letter and the corpus gained 51 anchored drawings.
>
> The table was deliberately NOT committed: committing it would make 6.16 / 9.54 / 31.83 the floor that
> regress.py compares against and the three regressions would stop being visible. It is preserved as
> FINDINGS/RANKING-04DEC-ea8e0248.csv instead, and the next run gets a 15-minute test (variant without
> attachSuperscripts, three documents) that settles the cause before it spends another corpus pass.

### The run before this one said

> Nothing moved because the pipeline was not running, and then the one thing I tried was refuted
> by the renderer that counts.
>
> **1. The gate was the work.** The run opened on `phase: classify` with `classify_gate.py` refusing:
> `DEFECT-CLASSES.md` covered 213 documents, `RANKING.csv` scored 243, and 30 scored documents were in no
> class at all. That is the same blocker the previous run named and handed over. It was not a classifier
> job waiting for a classifier - `classrow.py --write`, the tool that writes that file, crashed on every
> invocation on three separate bugs, so the file could not be regenerated by anyone. Fixed all three; the
> gate went NOT READY -> READY and the phase moved classify -> fix. Without that, this slot and every slot
> after it would have stopped in front of a finished phase.
>
> **2. The attempt was aimed correctly and refuted honestly.** 24 of the 35 one-check documents fail only
> `18_displacement`, so that is where the slot went. The bucket rule (largest laid height at or under the
> declaration, instead of a fixed 10-twip subtraction) improved `table-with-no-header-row` by 8.99
> share-points in LibreOffice - and took it from 47/47 to 46/47 in Google, measured on both arms in the
> same slot through Drive. The engine is reverted. The finding is that `share5` and Google can move in
> OPPOSITE directions on this construct, because LibreOffice honours `w:trHeight` literally while Google
> quantises it, so a declaration chosen to exploit the staircase shortens the LO row for real.
>
> **3. Why not simply land the revert of `8fb4f503`.** Because the bisect agent measured that it is
> load-bearing: it is what takes `mobile-bill` and `electricity-bill` to 47/47 in Google, and `89263eab`
> depends on the alternation it creates. Reverting buys ~40 documents in LibreOffice and costs two clean
> documents in Google. The landable change is a per-row rung, and the per-row rule I built this slot is
> now measured and does not work as written.
>
> **4. What blocks the next run, precisely.** `regress.py --check` refuses every engine commit because the
> docx table was measured on `070054f9fae91c57` and the tree is `ea8e0248e6d72c51` - 176 documents still
> carry a verdict from an older engine. That is `gverify.py --plan 176`, about 3 runs at 60 documents each,
> and until it is done no engine change can be committed however well it measures.

Accounts share 11% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **5.7 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 00:02 → running · 0 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 0 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| report - the report and the chain | **0 min** | `######################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
