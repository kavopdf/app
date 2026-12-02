# P2W Fixer - Run Report

<<<<<<< HEAD
**02 Dec 2026 · slot 14:57 → running IST · 1h 12m**
=======
**02 Dec 2026 · slot 15:11 → running IST · 1h 12m**
>>>>>>> e0745b8 (report: 02 Dec 16:41 fixer slot - instrument lead, per-pod soffice profile; note the lastmessage clock refusal)

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries dejavusans-plan-, 59c-spec-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       54 clean of 206 scored in Google;  211 clean of 214 in txt vs the stores say: ['today       52 clean of 206 scored in Google;  211 clean of 214 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
<<<<<<< HEAD
| Working on | `60_text_column_right_edge` - taken from the pending list (60 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `60_text_column_right_edge` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:05 | **lead** | 0/None | The publisher was never the blocker: P2W_ENGINE_SRC=/scratch/work/CS scored 213/213 on the patched tree in six calls, and rank.py published it. With that out of the way the gate refused on 9 documents |

## Why nothing moved, in this run's own words

> **The fix was not refused by the tool that was blamed for it.** Two runs said the serif rename could not land
> because `benchmarks/p2w.py` scores a clone at `/scratch/work/p2w/repo` and cannot score a fixer's tree. That
> is now refuted by measurement: `P2W_ENGINE_SRC=/scratch/work/CS` scored **213 of 213** documents on the
> patched engine in six calls and `rank.py` published the table. Six calls, about 17 minutes - that is the whole
> cost of making an engine patch scoreable, and it is the first thing any run holding an engine patch should do.
>
> With the publisher out of the way the gate refused for the reason it has always refused, and this run measured
> what that reason costs. The pod has **22 DejaVu faces and 0 Libre Baskerville**. The corpus's DejaVu documents
> are drawn in DejaVu, so today's `.docx` renders as a near-perfect match in LibreOffice
> (`313_power_of_attorney` share@5 = 0.11) and the renamed one falls back to a face that is not DejaVu at all
> (10.94). Nine documents, +7.68 to +11.25, every one of them a DejaVu Serif document.
>
> Libre Baskerville is in Google Docs' font menu; the pod did not have it, so the pod was not modelling the
> renderer it exists to model. Fetched from `google/fonts`, installed, `fc-cache -f`, then the 37 documents that
> declare the new face re-rendered and re-scored with their cached PNGs and stored rows **moved** aside rather
> than deleted. The same change now reads **27 documents up by 0.01 to 1.22 points, worst +1.22**. `rank.py`:
> *"OK: no regressions against baseline"*. `regress.py --check` still refused, on the stricter last-commit
> comparison.
>
> So the proxy inflated this change's penalty by roughly tenfold, silently, because nothing in the pipeline
> records which fonts a table was measured under. The rename was **reverted rather than landed**: 27 documents
> up is a trade, and rule 3 does not authorise a trade. What the next run needs is the leg that can see the
> gain - the gate's own `google-leg` reports `BLIND - no Google result is newer than the engine source` - so
> either collect fresh Google results for those 27 into `benchmarks/gverify/` and re-run the gate with its
> Google leg awake, or park the rename with the proof that it is a LibreOffice-only cost.
>
> Two sub-agent results also change the next run's plan. **`59-C` is not 15.1 documents clean** - the 24 Nov
> finding measures step 1 at 2 of 45, 15.1 is `clean_leverage()` (a share of a check's weight, not a count), and
> 0 or 1 documents would go clean; `HANDOFF.md` already says not to open it as written. And the DejaVu **Sans**
> plan (69 documents) has its patch shape confirmed but its predicted pass is optimistic: -0.94 % against Work
> Sans's own 2.47 % mean absolute error, so the check's window decides it, not the mean.

### The run before this one said

=======
| Working on | `-` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Nothing was moved because the slot went into the gate that refuses everything, and that gate turned
> out to be a measurable cost rather than a wall.
>>>>>>> e0745b8 (report: 02 Dec 16:41 fixer slot - instrument lead, per-pod soffice profile; note the lastmessage clock refusal)
>
> **The landing block is the render leg, and its biggest single cost was a per-process cold start.**
>
<<<<<<< HEAD
>
>
> **The fix was already measured and was never committed.** `grep -rn librebaskerville app/ tools/` on main this
> morning returned nothing. The 01 Dec run measured `dejavuserif -> Libre Baskerville` at 5 documents clean in
> Google and wrote it up; the change never landed, so the corpus still renders DejaVu Serif as Arial and 29
> documents still fail `60_text_column_right_edge` for a reason that was solved three days ago. This run rebuilt
> it, rebuilt the engine (28 s), converted the five solo-60 documents and pushed two of them through Drive.
=======
> `benchmarks/p2w.py` gave soffice a user profile named after the process id and a random suffix — one
> profile per process. I measured what such a profile costs, hand-run, one binary, on this pod: a
> brand-new profile spent well over three minutes on its first dozen documents; the second profile
> built on the same pod spent under half that; a profile that had already converted something did the
> same dozen in twenty seconds. So the cold start is per profile, not per pod and not per document, and
> it is measured in minutes.
>>>>>>> e0745b8 (report: 02 Dec 16:41 fixer slot - instrument lead, per-pod soffice profile; note the lastmessage clock refusal)
>
> Every `score-slice.py` invocation paid it again, and so did every `fresh=True` retry inside
> `soffice_pdf`. At a slice budget under five minutes that is one chunk of a dozen documents per
> slice — which is exactly the shape the earlier run recorded as "two hundred and three of two hundred
> and twelve in seven slices, nine never rendered, `rank.py` refuses".
>
> The profile is now one directory per pod, swept for orphans once per process before the first
> launch, and `fresh=True` still takes its own unused directory. Driving `p2w.prerender()` over the
> whole corpus at a fixed budget per call, the unpatched code rendered sixteen documents in the first
> slice and the patched code rendered forty, then forty, then sixty-three — sixteen became sixty-three,
> and the cost is now paid once per pod instead of once per slice. The full numbers are in
> `FINDINGS/02DEC-PROFILE-IS-PER-POD-NOT-PER-PROCESS-1615-relay.md`.
>
> **Then the tail refused, and it is not the same cause.** After most of the corpus rendered, a further
> slice added nothing, and two of the documents still missing do not render by hand either: each was
> given a profile nobody had used, warmed first, and over a minute and a half alone, and neither wrote a
> PDF. So part of the "unrenderable" set is the document — most likely the `.docx` this engine writes
> for it — and not the pod, and `PRE/.soffice-fail` is right to retire those two. The rest of the
> missing documents are still unclassified between starved by the slice and genuinely hanging; that
> split is the next run's first job, and it is cheap now that a slice renders sixty-three instead of
> sixteen.
>
> **What is committed, and what it is worth.** One commit, `benchmarks/p2w.py` only, instrument, no
> engine change: `scope.py` reads nothing, `regress.py --check` passes on the unchanged tables, and the
> gate accepted it. It moves no document and this report claims none. Its worth is that the next run
> can spend its slot converting and scoring instead of rebuilding a font cache seven times.
>
> **Also measured, and worth not rebuilding:** a single soffice launch costs about twenty seconds on
> this pod whatever it converts — a dozen documents in one launch take twenty to thirty seconds, one
> document alone takes twenty. That is why the isolated retry path is so expensive here, and why the
> `prerender` tail — a starved batch followed by a dozen single-document retries — burns a whole slice
> on a dozen documents.

Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
<<<<<<< HEAD
| Measured | **35 min ago** |
=======
| Measured | **50 min ago** |
>>>>>>> e0745b8 (report: 02 Dec 16:41 fixer slot - instrument lead, per-pod soffice profile; note the lastmessage clock refusal)
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
<<<<<<< HEAD
| `dejavusans-plan-01` | 14:59 | 14:59 | 15:10 | 11 min |
| `59c-spec-01` | 15:00 | 14:59 | 15:10 | 11 min |
=======
| `instA-01` | find the exact code that starves the 90 s render leg | 16:09 | - | not recorded |
>>>>>>> e0745b8 (report: 02 Dec 16:41 fixer slot - instrument lead, per-pod soffice profile; note the lastmessage clock refusal)

## Timing

| | |
|:--|:--|
<<<<<<< HEAD
| Slot window | 14:57 → running · 1h 12m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 242 |
| Longest silence | **10.0 min** — from 14:57:00, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
=======
| Slot window | 15:11 → running · 1h 12m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 45 |
| Longest silence | **9.8 min** — from 15:57:57, after `relay: render probe slice 4` |
| Silences over 2 min | 10 |
>>>>>>> e0745b8 (report: 02 Dec 16:41 fixer slot - instrument lead, per-pod soffice profile; note the lastmessage clock refusal)
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
<<<<<<< HEAD
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **15 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **38 min** | `############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **7 min** | `##` |
| other - not attributed to a tool | **8 min** | `###` |

The unattributed row is 17 distinct beat(s) that matched no phase. They said:

- `engine built, checking the gate`
- `relay: cloned, phase=fix, about to read`
- `score pass: 59/213, continuing`
=======
| setup - claim, housekeeping, reading the gate | **3 min** | `#` |
| build - compiling the engine | **3 min** | `#` |
| fix - diagnose and change the engine | **4 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **42 min** | `#############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **15 min** | `#####` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `relay: patching the per-process profile cold start`
- `relay: writing the report`
>>>>>>> e0745b8 (report: 02 Dec 16:41 fixer slot - instrument lead, per-pod soffice profile; note the lastmessage clock refusal)
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

<<<<<<< HEAD
READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 30 item(s) you can close - run pending.py and take them in its order before the class below. Land the single-line cell-box patch: git apply tools/p2w-bench/patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch, build (engine ffff788a45e8e14f), corpus-convert --ensure, score-slice the full corpus (~28 min), regress.py --stamp, then attempt.py --moved <n> --outcome kept. Both content legs already PASS on that engine (FINDINGS/18-displacement-CELLBOX-PATCH-GATE-VERIFIED-ON-TODAYS-TREE-02DEC-relay.md). Do NOT open 59-C as written - falsified 29 Nov.
=======
READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 29 item(s) you can close - run pending.py and take them in its order before the class below. Land the single-line cell-box patch: git apply tools/p2w-bench/patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch, build (engine ffff788a45e8e14f), corpus-convert --ensure, score-slice the full corpus (~28 min), regress.py --stamp, then attempt.py --moved <n> --outcome kept. Both content legs already PASS on that engine (FINDINGS/18-displacement-CELLBOX-PATCH-GATE-VERIFIED-ON-TODAYS-TREE-02DEC-relay.md). Do NOT open 59-C as written - falsified 29 Nov.
>>>>>>> e0745b8 (report: 02 Dec 16:41 fixer slot - instrument lead, per-pod soffice profile; note the lastmessage clock refusal)

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
