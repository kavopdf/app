# P2W Fixer - Run Report

**30 Nov 2026 · slot 18:56 → running IST · 20 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; kept change: 1 code commit(s) in this window, first: fixer 30 Nov: 18_displacement guarded patch buil vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (55 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:15 | **lead** | 0/None | applied ROW-BORDER-PAIR-GUARDED-30NOV.patch to HEAD, built 072b500a4f61de28 in 38s, converted all 214 (0 failed, ~9.5 min), corpus-changed --list = 129 - matching the 30NOV brief independently. regres |

## Why nothing moved, in this run's own words

> **The one patch that would have moved documents was applied, built, converted and priced at the gate — and the
> price was 214 Google restamps with 25 minutes left, so it was reverted clean.**
>
> I took `18_displacement` because it is worth 53.2 clean documents, 26 documents fail nothing else, and it has a
> patch that was already proved in Google on 30 Nov: `ROW-BORDER-PAIR-GUARDED-30NOV.patch` takes
> `303_discharge_summary` 46/47 → **47/47** and `342_packing_list` 46/47 → **47/47**, with `314` unchanged check
> for check. That is two finished documents sitting one commit away. The reason it has never landed is not doubt
> about the fix; it is the cost of restamping the corpus.
>
> So this run priced that cost instead of guessing at it, and every number below is from this run's own build:
>
> - patch applies clean to HEAD `f4ce54f257d15f1c`; **build 38 s**; engine `072b500a4f61de28` — the same id the
>   30 Nov brief records, so the build is the one that was measured in Google.
> - corpus converted on it: **214 of 214, 0 failed, ~9.5 min** in three slices.
> - `corpus-changed.py --list` → **129 documents**. The brief's 129 was derived in another session from another
>   build; this run derived it again and got the same number. The patch's footprint is known and stable.
> - `regress.py --check` → **REFUSED**: *"table measured on f4ce54f257d15f1c, the tree is 072b500a4f61de28"*, and
>   the txt table moved too (`94a1bbbf…` → `f040162e…`) because `DocxWriter.java` is inside the txt fingerprint.
>
> The decisive fact is that the gate holds **one** engine stamp for the whole docx table, so a partial restamp
> does not count: 129 rows on the new engine and 85 on the old still reads as unmeasured. **Landing costs 214
> Google renders, not 129** — including the 85 documents whose bytes did not move. That is the arithmetic that has
> kept this patch on the shelf for two days, and it was never written down as a number.
>
> Two things came out of pricing it. First, the recorded blocker *"the restamp is one unbatchable platform
> `upload` call per document"* predates `gh-to-drive.py`, which uploads every stale-verdict `.docx` in one process
> at `--jobs 6` from a release asset, with `refresh-google.py` documented as "the whole Google loop in one
> command". That is a lead, not a fact — this run did not run either tool, so the next run must exercise them on a
> ten-document slice and record the rate, or record why they do not work. Second, the 129 is not caused by the
> correction but by it being applied to **every** ruled row whether or not that row is the one the check
> complains about; a predicate that engages only where the source pitch is off Google's 0.75 pt grid **and** the
> row is the first after a page break would take the footprint from 129 to the failing documents — one slice, not
> 214. That design is written into
> `FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-PRICED-AND-REVERTED-30NOV-fixer.md` §4 so the next run starts from it.
>
> I did not start the restamp with 25 minutes left. A restamp killed mid-flight leaves the engine dirty and the
> next run has to discover that; a clean revert costs 35 seconds. The tree is on HEAD, the corpus is rebuilt on
> HEAD, `regress.py --check` PASSES, and no document is worse.
>
> What I would do with the next slot, in order: run `gh-to-drive.py` and `refresh-google.py` on ten documents and
> write the rate down; if 214 restamps fit in 25 minutes, land the patch the same run. If they do not, implement
> §4's predicate, because that is the difference between a 214-render commit and a 30-render one.

## The txt

| | |
|:--|:--|
| Measured | **1.0 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 18:56 → running · 20 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 59 |
| Longest silence | **3.0 min** — from 19:03:25, after `corpus-slice: 20 of 214 converted` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | the agent returned an empty list of usable numbers - 57 of 213 documents scored in 1495 s, nothing measurable; |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###` |
| build - compiling the engine | **13 min** | `##############` |
| measure or build - a conversion, screen or compile writes no beacon | **1 min** | `#` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `applying guarded row-pitch patch, build next`
- `18_displacement -> lead`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## Agents: none deployed, and the cost of deploying them

No subagent was deployed this run, and that is the brief's own ruling rather than a shortcut. On a scheduled
run `delegate_task` cannot run in the background: it returns without a delegation id and the run has no later
turn for an answer to arrive in, so every deployment is a **blocking** call. That is pending item 8, still
OPEN — "a scheduled run still has no later turn for an agent to answer in". The brief's measured cost of
ignoring it is on record: *"a run that spends 49 minutes of a 99-minute slot on agents has made one attempt and
will land nothing, and that is exactly what the last three runs did."* This run's slot went to a build, a
214-document conversion and a gate measurement instead, and the release guard is released with `--force` and
this paragraph as the reason the guard asks for.
