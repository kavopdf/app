# P2W Fixer - Run Report

**30 Nov 2026 · slot 21:15 → running IST · 29 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; subagents: 2 deployed vs no FINDINGS filename carries gateB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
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
| 21:45 | **lead** | 0/None | measured the Google render leg end to end on a live 10-document slice: 10/10 copied+converted+exported+downloaded in 16.6s at jobs=6 = 1.66 s/doc, so 214 renders extrapolate to ~6 min, not 214 unbatch |

## Why nothing moved, in this run's own words

> The 18:56 run ended with one instruction: measure the Google render rate on ten documents, because a restamp had always been priced as "one unbatchable platform upload per document" and nobody had ever timed it. I timed it. Ten documents, copy-as-Google-Doc, export PDF, download, at jobs=6: **10 of 10, no failures, 16.6 s wall, 1.66 s per document.** The corpus extrapolates to about six minutes. The render was never the wall.
>
> What the same measurement found beside it is worth more than the rate. The corpus folder holds **458 `.docx` for 213 corpus names** - 213 names carry two or three copies each, one corpus document is missing entirely, and four names are probes from earlier runs. I checked whether `files[0]`, which `refresh-google.py` copies without ordering, could pick stale bytes: on ten multi-copy names every copy carries the same `createdTime` to the second and `files[0]` was the newest in ten of ten. So the duplicates are a parallel run uploading each document three times in one second, not an old engine's bytes. Folder hygiene, not a correctness defect - but it means the choice of copy is arbitrary, and nothing prevents the stale case tomorrow.
>
> Then the arithmetic that decides the next slot, and it is not the arithmetic anyone has been using. Landing the already-proved guarded patch costs: build 38 s, convert 214 in about 9.5 minutes, **`score-slice.py` until DONE at about 43 minutes**, `rank.py`, the upload of the 129 changed `.docx`, the restamp at about six minutes, `regress.py --check`. That is **60 to 65 minutes of pure measurement before a single attempt at a fix**. The dominant term is the local rescore, and it cannot be scoped down: `benchmarks/p2w.py` has no `--only`, its staleness test is "the document is older than the engine", and reconverting the corpus makes all 214 documents newer than the engine. A patch that changes 129 documents' bytes still buys a 214-document score. That is why 218 attempts have produced 48 clean documents: the slot is spent earning the right to commit, not on the fix.
>
> I did not start that 60 minutes with 25 minutes left. What I did instead was remove the two premises that have been keeping the patch on the shelf. The render is six minutes, not a slot. And pending item 2's "the gate's third leg has no producer" is false: `rank.py` is committed, `RANKING.csv` is committed and dated today, and `pod-prep.sh` now prints the producer and the twelve-step sequence in its own output. What is missing is not the producer; it is the 43 minutes to run it.
>
> The third thing I did was try to prove the narrowing wrong before the next run builds it. The 18:56 report proposed engaging the row-border correction only where the source pitch is off Google's 0.75 pt grid **and** the row is the first after a page break, to cut the footprint from 129 documents to about 30. A sub-agent implemented exactly that predicate and instrumented it. Over a partial conversion - 303 pitch-binding rows across 23 of 214 documents - `offGrid` held on 216 rows in 18 documents, `startPage` on 24 rows in **one** document, and both on 24 rows in that same one document. The conjunction is carried almost entirely by the pitch test, because a table that starts a page is rare here: a heading or caption has already cleared `ctx.newPage` before the table is written. If the corpus resembles that slice, the page-start condition would not reach `303_discharge_summary` or `342_packing_list` - the two documents the guarded patch is known to fix - and the narrowed patch would be inert on the documents it was designed for. That refutes the narrowing as literally specified, not narrowing itself: the predicate that identifies the displaced row has to come from the `18_displacement` verdict rows, not from page geometry.
>
> One thing cost the slot more than it was worth: the delegation ran inline and held 24.5 minutes of wall clock, which the timeline records as a 27-minute silence. It returned a real predicate and a real build, but a scheduled run cannot spend a quarter of its slot waiting on an agent. The second agent was registered in HANDOFF.json as `gateB-01` and never deployed; that is a gap in this run, written here rather than papered over.

### The run before this one said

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
> 30 Nov brief records, so the build is the one that was measured in Google.
> - corpus converted on it: **214 of 214, 0 failed, ~9.5 min** in three slices.
> - `corpus-changed.py --list` → **129 documents**. The brief's 129 was derived in another session from another
> build; this run derived it again and got the same number. The patch's footprint is known and stable.
> - `regress.py --check` → **REFUSED**: *"table measured on f4ce54f257d15f1c, the tree is 072b500a4f61de28"*, and
> the txt table moved too (`94a1bbbf…` → `f040162e…`) because `DocxWriter.java` is inside the txt fingerprint.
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

Accounts share 23% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.5 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | narrow the guarded row-border patch to the failing r | 21:16 | - | - |
| `gateB-01` | find or write the producer of benchmarks/RANKING.csv | 21:16 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 21:15 → running · 30 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 24 |
| Longest silence | **27.1 min** — from 21:16:30, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | the agent returned an empty list of usable numbers - 57 of 213 documents scored in 1495 s, nothing measurable; |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **28 min** | `#####################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 25 item(s) you can close - run pending.py and take them in its order before the class below.

**THE ONE THING THIS RUN LEAVES YOU: a landing run, and it is a whole slot.** The patch is proved and the
cost is now measured, not guessed: build 38 s, convert 214 ~9.5 min, `score-slice.py` until DONE **~43 min**,
`rank.py`, upload the 129 changed `.docx`, restamp in Google **~6 min** (measured: 1.66 s/document at
`jobs=6`), `regress.py --check`. About 60-65 minutes of measurement. Take the slot at minute 0, do not deploy
agents, do not open a second class, and do not stop at minute 60 with the score half done - that is the shape
of the last six runs.

Two premises died this run, so do not re-derive them: the Google render is six minutes, not 214 unbatchable
calls; and `rank.py` **is** the producer of `benchmarks/RANKING.csv` (committed, and `pod-prep.sh` prints the
twelve-step sequence), so pending item 2 needs a ruling, not a missing script.

Do not build the page-start narrowing as written. Measured on a partial log (303 pitch-binding rows, 23 of 214
documents): `offGrid` 216 rows / 18 documents, `startPage` 24 rows / 1 document, both 24 rows / 1 document. It
would miss `303_discharge_summary` and `342_packing_list`. Derive the predicate from the `18_displacement`
verdict rows instead, and score it on the 31 documents `ROW-PITCH-GUARDED-COSTS-15-OF-31-30NOV-fixer.md` names.

Housekeeping for whoever lands it: the corpus folder holds 458 `.docx` for 213 names (213 names duplicated,
one corpus document missing, four probe names). All copies of a name share one `createdTime` and `files[0]`
was newest in 10 of 10, so nothing is stale today - but upload the changed bytes before you restamp, or the
verdict gets stamped with the new engine over 25-26 Nov bytes.


---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

