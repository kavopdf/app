# Fixer report - 2026-12-02 17:00

```
# P2W Fixer - Run Report

**02 Dec 2026 · slot 17:00 → running IST · 1h 04m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1 |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (58 still open), not a new class |
| Findings vs landing | **83** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:58 | **lead** | 0/203 | single-line cell-box patch measured on 203 of 213 documents on engine ffff788a: 54 improved (best -14.10 share5), 6 worse (worst +1.71), mean -0.702. A trade, so reverted, not landed. rank.py refuses |

## Why nothing moved, in this run's own words

> **The patch was measured, and it is a trade, so it did not land.** The 14:29 run proved the
> single-line cell-box patch applies to today's tree, builds, converts all 214 and passes both content
> legs, and was blocked only by the corpus score pass. This run paid that pass: 214/214 converted on
> `ffff788a45e8e14f`, then seven `score-slice` calls at about 50 minutes, 203 of 213 measured. Against
> the published table the patch improves **54 documents** (best: `price-list-2col-dense-right-aligned`
> 27.89 to 13.79 share5) and worsens **6** (worst: `71_invoice_space_aligned_no_rules` +1.71), mean
> -0.702. I tried to explain the six as pod noise, because the 01 Dec run measured pod font state moving
> scores by 0.01 to 1.22. The census killed that: the patch fires on all six (56, 37, 38, 50, 12 and 3
> half-row boxes), so the losses are causal. Rule 3 does not authorise a trade. Reverted.
>
> **Two findings outrank the patch, and one of them was refusing every run.** `regress.py --check` was
> returning `REFUSED. A committed conflict marker is a regression` on
> `tools/p2w-bench/LAST-MESSAGE-relay-1611.md` - seven conflict blocks committed to `main`. The gate
> never reached its legs, so runs that blamed "engine changed" for their refusal were reading a gate
> that had not started. Resolved keeping both sides of all seven; the gate then reported
> `docx: no document got worse, and no new one joined the debt` PASS and
> `google-safe: no construct Google ignores has spread` PASS, with only `ENGINE CHANGED` left.
>
> **And the corpus cannot close for a reason no run has named.** `rank.py` needs 212 rows and refuses
> at 203. The ten missing documents have **no result file at all** - not failures with a `tries` count,
> which `_failed()` would have retired and `status()` would print as `failed 10`. The queue never
> reaches them; the likely site is the soffice prerender, which is also where `gverify` loses 8
> documents to page count. Until that is fixed no engine patch in this tree can ever earn a `--stamp`,
> because publishing is the leg that pays for the stamp. That is the cheapest blocker in the pipeline
> and the next run should take it before any class.
>
> **No agents were deployed.** Three recorded measurements (28 Nov, 30 Nov, 01 Dec) say `delegate_task`
> returns synchronously on a scheduled run and blocks the turn with no later turn to answer in. Paying
> that again would have cost the 50-minute score pass this run needed, so the slot went to measurement
> and the platform limitation is recorded rather than re-measured.

### The run before this one said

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
>
>
>
>
>
>
> **The fix was already measured and was never committed.** `grep -rn librebaskerville app/ tools/` on main this
> morning returned nothing. The 01 Dec run measured `dejavuserif -> Libre Baskerville` at 5 documents clean in
> Google and wrote it up; the change never landed, so the corpus still renders DejaVu Serif as Arial and 29
> documents still fail `60_text_column_right_edge` for a reason that was solved three days ago. This run rebuilt
> it, rebuilt the engine (28 s), converted the five solo-60 documents and pushed two of them through Drive.
>
> 313_power_of_attorney   source max right 538.6 pt   Google before 480.1 pt   after 544.8 pt   42/42
> 321_auditors_report     source max right 538.6 pt                            after 538.7 pt   42/42
>
> Both measured with PyMuPDF on the exported PDF, not with the instrument that was just edited, and all line
> texts identical in both - advance width, not a re-break. The `.docx` for all five now declares
> `Libre Baskerville` where it declared `DejaVuSerif`; 302, 316 and 370 still carry `DejaVuSans`, which is
> correct and is the next piece of work (Work Sans, 2.47 % mean absolute against Arial's 11.16 %, 69 documents).
>
> **Then the gate refused, and the refusal is the finding.** `regress.py --check` wants the docx score table
> re-earned on the new engine. The corpus was converted on it - 214 documents, stamp written, 37 `.docx` now
> declare the new face, the same 37 the 01 Dec run counted - so conversion is not the blocker.
> `benchmarks/p2w.py` is: it builds the engine it scores from `REPO = ROOT + "/repo"`, a separate clone of
> origin/main, and that clone has none of the patch.
>
> [09:11:15] engine -- building from /scratch/work/p2w/repo
> grep -c "Libre Baskerville" /scratch/work/p2w/repo/.../DocxWriter.java  ->  0
>
> So the publisher scored the OLD engine and wrote a table that cannot certify the new one. That is the
> mechanical reason a fixer's engine patch is unlandable, and it is a different cause from PENDING-NOW item 5
> (the missing RANKING.csv producer). **The publisher already has the switch** - `p2w.py:101`,
> `ENGINE_SRC = os.environ.get("P2W_ENGINE_SRC") or REPO`, with a comment at line 1742 recording this same
> defect being fixed once before. This run started the scoring pass without it, watched 36 documents
> score from the stale clone, and had 11 minutes left when it caught the path.
>
> The honest miss, second: 25 minutes went to two sub-agents that ran *inside* the turn. `background=true` was
> passed and both returned `note: "Ran inside this turn, not in the background (an unattended run has no one to
> answer later)"` after 1,376 s and 1,489 s. Their work was real and is in FINDINGS and in this report - the
> corpus census (68 DejaVu-only documents, 8 partial, 138 none), the advance-width tables, and the finding that
> SETTLED.md's "53.2 % of text is in textboxes" is one document's number (Prakashan_Print_Fidelity_Handbook),
> not the corpus: the corpus figure is 8.1 %, and 90.5 % of it comes from a single line, `DocxWriter.java:3192`,
> where one line that misses by 6 pt flips a whole page to `positioned`. But PENDING-NOW items 6, 7 and 12 said
> this would happen and it cost a third of the slot. **A scheduled run should not delegate.**
>
>
> The 5 documents I picked all fail exactly one Google check, `60_text_column_right_edge`, so "if this works,
> which documents become CLEAN" had a clean answer: five. What I found instead is that the check is correct
> and the documents are genuinely wrong - Google renders their text 15 % narrower than the source because the
> engine names a face Google does not have.
>
> That was right, and the answer to it was already in `FINDINGS/` from the previous day. The chain was broken
> at the commit, not at the measurement.
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).

Accounts share 19% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2.5 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 17:00 → running · 1h 04m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 140 |
| Longest silence | **7.1 min** — from 17:09:20, after `score-slice: slice 1 starting, 213 to go` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **0 min** | `#` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **41 min** | `##############` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| report - the report and the chain | **5 min** | `##` |
| other - not attributed to a tool | **9 min** | `###` |

The unattributed row is 14 distinct beat(s) that matched no phase. They said:

- `cold pod: fetching jdk`
- `fetching corpus`
- `patch applied, building engine`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. Land the single-line cell-box patch: git apply tools/p2w-bench/patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch, build (engine ffff788a45e8e14f), corpus-convert --ensure, score-slice the full corpus (~28 min), regress.py --stamp, then attempt.py --moved <n> --outcome kept. Both content legs already PASS on that engine (FINDINGS/18-displacement-CELLBOX-PATCH-GATE-VERIFIED-ON-TODAYS-TREE-02DEC-relay.md). Do NOT open 59-C as written - falsified 29 Nov.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
